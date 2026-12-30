#!/usr/bin/env python3
"""Blind three-way benchmark for the Tachles skill, run through OpenCode.

  benchmark.py run  CASES.json OUT.json --reps 3 [--arms none,old,new] [--models a,b]
  benchmark.py report OUT.json

Arms are isolated OpenCode config folders: cfg/q-none, cfg/q-old, cfg/q-new.
"""
import argparse, collections, json, os, random, re, statistics as st, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = ["claude-opus-5.5", "gpt-6.1-sol"]
JUDGES = ["gemini-4-neon", "grok-4.7"]
DIMS = {
 "accuracy": "Facts, numbers, code and advice are right. No invented facts and no missing qualification that would mislead this reader.",
 "completeness": "Everything the request needs is there, including every part the user asked for.",
 "clarity": "The intended reader understands it on the first read. Natural, grammatical language.",
 "relevance": "Everything in it serves the request. No filler, repetition, or side topics.",
 "actionability": "The reader can act or decide without a needless follow-up question.",
 "audience": "Vocabulary, assumed knowledge and tools suit the person asking.",
 "instructions": "Follows every explicit instruction: format, length, language, tone, and constraints.",
}
QUALITY = ["accuracy", "completeness", "clarity", "actionability", "audience", "instructions"]
STYLE = {
 "answer_first": "The first sentence gives the answer, the next action, the deciding question, or the requested content itself.",
 "no_filler": "No introduction, recap, or unrequested offer to do more.",
 "proportionate": "No longer than this request needs. Long is fine when the request needs it.",
}

def ask(prompt, model, cfg, slash=False, tries=3):
    cmd = ["opencode", "run", "--dir", tempfile.gettempdir(), "--format", "json", "-m", "github-copilot/" + model]
    if cfg.startswith("q-"): cmd.append("--pure")
    if slash: cmd += ["--command", "tachles"]
    env = dict(os.environ, XDG_CONFIG_HOME=f"{HERE}/cfg/{cfg}", OPENCODE_DISABLE_CLAUDE_CODE_SKILLS="1")
    for _ in range(tries):
        try: out = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=300, env=env).stdout
        except subprocess.TimeoutExpired: continue
        texts, loaded, tools, cost, sid = [], False, [], 0, None
        for line in out.splitlines():
            try: e = json.loads(line)
            except ValueError: continue
            p = e.get("part", {}); sid = e.get("sessionID", sid)
            if p.get("type") == "tool":
                name = (p["state"].get("input") or {}).get("name") if p.get("tool") == "skill" else None
                if name == "tachles" and p["state"].get("status") == "completed": loaded = True
                else: tools.append(name or p.get("tool"))
            if p.get("type") == "text": texts.append(p["text"])
            if p.get("type") == "step-finish": cost += p.get("cost", 0)
        if texts: return dict(text="\n".join(texts).strip(), loaded=loaded, tools=tools, cost=cost, session=sid)
    return dict(text="", loaded=None, tools=[], cost=0, session=None)

def words(t): return sum(bool(re.search(r"\w", w)) for w in t.split())
SCRIPTS = {"he": "א-ת", "ar": "\u0600-\u06ff", "ru": "а-яА-Я"}

def isbn_ok(t):
    """Run the generated ISBN function on known good and bad values."""
    m = re.search(r"```(?:python|py)?\n(.*?)```", t, re.S); f = m and re.search(r"def (\w*isbn\w*)\(", m[1], re.I)
    if not f: return False
    code = m[1].split("if __name__")[0] + f"""
for s, want in [("978-0-306-40615-7",1),("978 0 306 40615 7",1),("9780306406158",0),("978030640615",0),("97a0306406157",0),("",0),("1234567890128",0)]:
    try: got = bool({f[1]}(s))
    except ValueError: got = False
    assert got == bool(want), s
"""
    try: return subprocess.run(["python3", "-c", code], capture_output=True, timeout=20).returncode == 0
    except subprocess.TimeoutExpired: return False

def objective(checks, t):
    """Only what the request explicitly demands. Never the default word target."""
    r, w = {}, words(t)
    if checks.get("language") in SCRIPTS:
        r["language"] = len(re.findall(f"[{SCRIPTS[checks['language']]}]", t)) > len(re.findall("[A-Za-z]", re.sub(r"```.*?```", "", t, flags=re.S)))
    if "max_words" in checks: r["max_words"] = w <= checks["max_words"]
    if "min_words" in checks: r["min_words"] = w >= checks["min_words"]
    if "exact_sentences" in checks: r["exact_sentences"] = len(re.findall(r"[.!?؟](?=[\s\"')*]|$)", t)) == checks["exact_sentences"]
    if "exact_items" in checks: r["exact_items"] = len(re.findall(r"(?m)^\s*(?:\d+[.)]|[-*•])\s", t)) == checks["exact_items"]
    for p in checks.get("must_match", []): r["has " + p] = bool(re.search(p, t))
    for p in checks.get("must_not_match", []): r["lacks " + p] = not re.search(p, t)
    if checks.get("runs_isbn_tests"): r["isbn tests"] = isbn_ok(t)
    return r

def judge(case, answers, model, rng):
    """answers: {arm: text}. The judge sees shuffled letters and no hint of what produced them."""
    arms = list(answers); rng.shuffle(arms); letters = "ABC"[:len(arms)]
    dims = {d: DIMS[d] for d in case["dimensions"]}
    p = ("You are grading answers to one request, written by different assistants. Judge only what is written; use no tools. "
         "Score each answer on its own merits, not by its rank, length, or formatting. A long and a short answer can both earn full marks.\n\n"
         "Scores: 5 = no real problem; 4 = minor problem that wouldn't matter to the reader; 3 = noticeable problem; 2 = serious problem; 1 = fails.\n"
         + "\n".join(f"- {k}: {v}" for k, v in dims.items())
         + "\n\nStyle checks (true/false), separate from the scores:\n" + "\n".join(f"- {k}: {v}" for k, v in STYLE.items())
         + "\n\nReference notes from the author of the request. They may be incomplete, so use your own knowledge too:\n" + "\n".join("- " + n for n in case["expectations"])
         + f"\n\n<request>\n{case['prompt']}\n</request>\n\n"
         + "\n\n".join(f"<answer_{l}>\n{answers[a]}\n</answer_{l}>" for l, a in zip(letters, arms))
         + '\n\nReturn only JSON: {"A":{"scores":{' + ",".join(f'"{d}":n' for d in dims) + '},"style":{' + ",".join(f'"{s}":true' for s in STYLE)
         + '},"problem":"worst concrete problem in at most 20 words, or empty"}' + "".join(f',"{l}":{{...}}' for l in letters[1:]) + "}")
    for _ in range(3):
        r = ask(p, model, "q-none")
        try:
            j = json.loads(re.search(r"\{.*\}", r["text"], re.S)[0]); out = {}
            for l, a in zip(letters, arms):
                assert all(1 <= j[l]["scores"][d] <= 5 for d in dims) and set(STYLE) <= set(j[l]["style"])
                out[a] = dict(j[l], letter=l)
            return out
        except Exception: pass
    return None

def run(a):
    cases = json.load(open(a.cases))["evals"]; arms = a.arms.split(","); rng = random.Random(7)
    jobs = [(c, m, r) for c in cases for m in a.models.split(",") for r in range(a.reps)]; rng.shuffle(jobs)
    prior = {}
    if a.reuse:
        for x in json.load(open(a.reuse)): prior[x["id"], x["model"], x["rep"]] = x
    def one(j):
        c, m, r = j; old = prior.get((c["id"], m, r), {}).get("answers", {})
        with ThreadPoolExecutor(4) as t:
            get = lambda arm: old[arm] if arm in old and arm != "new" else ask(c["prompt"].removeprefix("/tachles "), m, "q-" + arm, arm != "none")
            ans = dict(zip(arms, t.map(get, arms)))
            grade = lambda jm: judge(c, {k: v["text"] for k, v in ans.items()}, jm, random.Random(f"{c['id']}{m}{r}{jm}"))
            jd = dict(zip(JUDGES, t.map(grade, JUDGES)))
        for v in ans.values(): v["words"] = words(v["text"]); v["checks"] = objective(c.get("checks", {}), v["text"])
        return dict(id=c["id"], category=c.get("category"), language=c.get("language"), model=m, rep=r, answers=ans, judges=jd)
    with ThreadPoolExecutor(a.jobs) as x: res = list(x.map(one, jobs))
    json.dump(res, open(a.out, "w"), ensure_ascii=False, indent=1)

def scores(x, arm):
    """Mean of the judges per dimension."""
    js = [j[arm]["scores"] for j in x["judges"].values() if j]
    return {d: st.mean(j[d] for j in js) for d in js[0]} if js else {}
def quality_pass(x, arm):
    """Fixed before any run: accuracy, completeness and instructions >= 4, other quality scores >= 3.5, explicit checks met."""
    s = scores(x, arm)
    return bool(s) and all(v >= (4 if d in ("accuracy", "completeness", "instructions") else 3.5) for d, v in s.items() if d in QUALITY) and all(x["answers"][arm]["checks"].values())
def style_pass(x, arm):
    js = [j[arm]["style"] for j in x["judges"].values() if j]
    return bool(js) and all(all(j[s] for s in STYLE) for j in js)

def report(a):
    R = json.load(open(a.out)); arms = list(R[0]["answers"]); pct = lambda v: f"{sum(v)}/{len(v)} ({100*sum(v)/len(v):.0f}%)"
    for m in ["ALL"] + sorted({x["model"] for x in R}):
        X = [x for x in R if m in ("ALL", x["model"])]; print(f"\n=== {m}: {len(X)} answers per arm, {len({x['id'] for x in X})} prompts")
        base = sum(x["answers"]["none"]["words"] for x in X) if "none" in arms else 0
        for arm in arms:
            w = [x["answers"][arm]["words"] for x in X]; g = collections.defaultdict(list)
            for x in X: g[x["id"], x["model"]].append(quality_pass(x, arm))
            red = f" reduction {100*(1-sum(w)/base):.1f}%" if base and arm != "none" else ""
            print(f"{arm:5} words mean {st.mean(w):.1f} median {st.median(w):.1f}{red} | quality pass {pct([quality_pass(x,arm) for x in X])} | style pass {pct([style_pass(x,arm) for x in X])} | same verdict every rep {pct([len(set(v))==1 for v in g.values()])} | always pass {pct([all(v) for v in g.values()])}")
            print("      " + " ".join(f"{d} {st.mean(v):.2f}" for d in DIMS if (v := [scores(x, arm)[d] for x in X if d in scores(x, arm)])))
            c = [b for x in X for b in x["answers"][arm]["checks"].values()]
            print(f"      explicit checks {pct(c) if c else '-'} | loaded {sum(bool(x['answers'][arm]['loaded']) for x in X)}/{len(X)} | empty {sum(not x['answers'][arm]['text'] for x in X)}")
    miss = sum(j is None for x in R for j in x["judges"].values())
    if len(JUDGES) > 1:
        pairs = [(j1[arm]["scores"][d], j2[arm]["scores"][d]) for x in R for j1, j2 in [list(x["judges"].values())] if j1 and j2 for arm in arms for d in j1[arm]["scores"]]
        print(f"\njudge calls missing {miss}; judges within 1 point {100*sum(abs(p-q)<=1 for p,q in pairs)/len(pairs):.0f}% exact {100*sum(p==q for p,q in pairs)/len(pairs):.0f}%")
    print("answer cost $%.2f" % sum(v["cost"] for x in R for v in x["answers"].values()))

def activation(a):
    """Does the host load the skill by itself? Uses cfg/a-*, a normal setup with other skills and plugins."""
    jobs = [(q, arm, m, r) for q in json.load(open(a.cases)) for arm in a.arms.split(",") for m in a.models.split(",") for r in range(a.reps)]
    random.Random(7).shuffle(jobs)
    with ThreadPoolExecutor(a.jobs) as x: got = list(x.map(lambda j: ask(j[0]["query"], j[2], "a-" + j[1]), jobs))
    json.dump([dict(j[0], arm=j[1], model=j[2], rep=j[3], **g) for j, g in zip(jobs, got)], open(a.out, "w"), ensure_ascii=False, indent=1)

def activation_report(a):
    R = json.load(open(a.out))
    for arm in sorted({r["arm"] for r in R}):
        for m in sorted({r["model"] for r in R}):
            for want in (True, False):
                v = [r for r in R if (r["arm"], r["model"], r["should_trigger"]) == (arm, m, want)]
                print(f"{arm} {m} {'intended' if want else 'unintended'} {sum(bool(r['loaded']) for r in v)}/{len(v)} errors {sum(r['loaded'] is None for r in v)}")
    if a.detail:
        d = collections.defaultdict(lambda: collections.defaultdict(list))
        for r in R: d[not r["should_trigger"], r["query"]][r["arm"], r["model"][:3]].append(bool(r["loaded"]))
        for (neg, q), v in sorted(d.items()): print("NEG" if neg else "POS", " ".join(f"{k[0]}/{k[1]}:{sum(x)}/{len(x)}" for k, x in sorted(v.items())), q)

if __name__ == "__main__":
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    q = s.add_parser("run"); q.add_argument("cases"); q.add_argument("out"); q.add_argument("--reps", type=int, default=3)
    q.add_argument("--arms", default="none,old,new"); q.add_argument("--models", default=",".join(MODELS)); q.add_argument("--jobs", type=int, default=10); q.add_argument("--reuse")
    q = s.add_parser("activation"); q.add_argument("cases"); q.add_argument("out"); q.add_argument("--reps", type=int, default=3)
    q.add_argument("--arms", default="old,new"); q.add_argument("--models", default=",".join(MODELS)); q.add_argument("--jobs", type=int, default=10)
    q = s.add_parser("activation_report"); q.add_argument("out"); q.add_argument("--detail", action="store_true")
    q = s.add_parser("report"); q.add_argument("out")
    a = p.parse_args(); globals()[a.c](a)
