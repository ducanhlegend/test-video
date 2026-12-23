"""Checks a draft script against the measured shape of the sample scripts, and for wording copied from them.

usage:
  python script_check.py <script.txt> [--family world|timetravel|roblox] [--seconds N]
                         [--samples <dir>] [--ngrams <file.json>] [--allow-names leo,mia]
  python script_check.py --build-ngrams <samples dir> <out.json>      (studio owner only; makes the fingerprint file)

The ranges are the min and max measured over the samples (see references/title-script-style.md).
The copy check compares five-word runs. The fingerprint file holds only hashes, not the samples' text.
Runs that two or more samples share ("and there's only one rule") are house phrases and are allowed.

Two things this file used to get wrong for Roblox, both fixed:
1. The length ranges were the 2-minute samples only (370-435 words, 49-68 sentences), so every short film
   flagged "words / sentences / longest sentence". --seconds now scales the ranges, and --family roblox
   uses the rules of references/roblox/R1_STORY.md instead of the old sample families.
2. The name list was hardcoded and had no escape hatch - "leo" is on it, and the kit's own example film
   uses Leo four times. It is now a WARNING (not a failure, since the sample texts are not shipped and the
   list cannot be verified) and --allow-names lets you accept a name you have chosen on purpose.
"""
import sys, os, re, json, glob, hashlib, statistics as st

WORD = r"[A-Za-z0-9'-]+"
def norm(t): return t.replace("\u2019", "'").replace("\u2018", "'")
def words_of(t): return re.findall(WORD, norm(t).lower())
def sentences(t): return [s.strip() for s in re.split(r"(?<=[.!?\u2026])[\u201d\"]?\s+", t) if re.search(r"[A-Za-z]", s)]
def grams(t, n=5):   # runs inside one sentence; a run that crosses a full stop is not a copied sentence
    out = []
    for s in sentences(norm(t)):
        w = words_of(s); out += [" ".join(w[i:i + n]) for i in range(len(w) - n + 1)]
    return out
def h(g): return hashlib.sha1(g.encode()).hexdigest()[:12]
def body_of(path):
    t = open(path, encoding="utf-8").read()
    if path.endswith(".md"): t = "\n".join(t.split("\n")[3:])
    return re.sub(r"\(the captions end here\)", "", t).strip()

if len(sys.argv) > 1 and sys.argv[1] == "--build-ngrams":
    count = {}
    for f in sorted(glob.glob(os.path.join(sys.argv[2], "*.md"))):
        for g in set(grams(body_of(f))): count[h(g)] = count.get(h(g), 0) + 1
    json.dump({"n": 5, "hashes": count}, open(sys.argv[3], "w"))
    print(f"{len(count)} five-word runs fingerprinted ({sum(1 for v in count.values() if v > 1)} shared house phrases) -> {sys.argv[3]}"); sys.exit()

args = sys.argv[1:]
def opt(name, default=None):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
    return default
family, sdir, ngf = opt("--family"), opt("--samples"), opt("--ngrams")
secs = opt("--seconds"); secs = float(secs) if secs else None
style = opt("--style", "roblox") if "--style" in args else opt("--style", None) or "roblox"
allow = [s.strip().lower() for s in (opt("--allow-names") or "").split(",") if s.strip()]
if not args: sys.exit(__doc__)
text = norm(open(args[0], encoding="utf-8").read().strip())
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ngf = ngf or os.path.join(here, "lab", "samples_ngrams.json"); sdir = sdir or os.path.join(here, "lab", "samples")
w = words_of(text); sents = sentences(text); lens = [len(words_of(s)) for s in sents]; low = text.lower()
if family is None:
    if low.startswith("in this town"): family = "roblox"
    elif low.startswith("in this world"): family = "world"
    elif low.startswith("i "): family = "timetravel"
    else: family = "world"
if family not in ("world", "timetravel", "roblox"):
    sys.exit(f"unknown --family {family!r}; use world, timetravel or roblox")

REF_SECONDS = 120.0                       # the samples were ~2-minute videos
RANGES = {   # (sample min, sample max) per family, measured on 120 s samples
    "world":      {"words": (370, 435), "sentences": (49, 68), "median sentence": (5, 7), "longest sentence": (16, 25), "sentences of 4 words or fewer %": (22, 41), "sentences starting And %": (4, 13), "quoted lines": (0, 9)},
    "timetravel": {"words": (225, 246), "sentences": (21, 29), "median sentence": (8, 11), "longest sentence": (20, 20), "sentences of 4 words or fewer %": (14, 28), "sentences starting And %": (0, 7), "quoted lines": (2, 8)},
}
SLACK = {"words": 15, "sentences": 5, "median sentence": 0.5, "longest sentence": 3, "sentences of 4 words or fewer %": 5, "sentences starting And %": 4, "quoted lines": 2}
first_words = [words_of(s)[0] for s in sents if words_of(s)]
got = {"words": len(w), "sentences": len(sents), "median sentence": st.median(lens), "longest sentence": max(lens),
       "sentences of 4 words or fewer %": round(sum(1 for x in lens if x <= 4) / len(lens) * 100),
       "sentences starting And %": round(first_words.count("and") / len(first_words) * 100), "quoted lines": (text.count("\u201c") + text.count('"')) // 2 if "\u201c" not in text else text.count("\u201c")}
issues, warnings = [], []
def row(name, value, ok, note="", warn_only=False):
    print(f"  {'ok   ' if ok else ('WARN ' if warn_only else 'CHECK')} {name:34s} {value}{('   <- ' + note) if note and not ok else ''}")
    if not ok: (warnings if warn_only else issues).append(name)
def info(name, value): print(f"  info  {name:34s} {value}")
def where(i): return round(sum(lens[:i]) / len(w) * 100)
WPM = 235 if style == "roblox" else 188

print(f"script check ({family} family{'' if not secs else f', {secs:g} s'}): {args[0]}")
print(f"  length at {WPM} words/min: {len(w) / WPM * 60:.0f} s" + ("" if not secs else f"   (you said {secs:g} s)"))

if family == "roblox":
    # ---- references/roblox/R1_STORY.md, which is what a Roblox film is judged by ----
    lo_w, hi_w = (2.3 * secs, 2.8 * secs) if secs else (2.3 * REF_SECONDS, 2.8 * REF_SECONDS)
    if secs and secs < 60:
        info("words", f"{len(w)}  (R1's 2.3-2.8 words/s rule covers 60-160 s films; {secs:g} s is shorter, so it is not applied)")
    else:
        row("words", f"{len(w)}  (expected {lo_w:.0f} to {hi_w:.0f} for {secs or REF_SECONDS:g} s)", lo_w * 0.85 <= len(w) <= hi_w * 1.15,
            "cut words or change --seconds")
    row("median sentence", f"{got['median sentence']}  (samples 5 to 7)", 4.5 <= got["median sentence"] <= 8.5)
    long12 = [i for i in range(len(sents)) if lens[i] > 12]
    extra = (": " + str([sents[i][:45] for i in long12[:2]])) if long12 else ""
    row("every sentence <= 12 words", f"{len(long12)} longer{extra}", not long12,
        "R1: the rule sentence must fit in one breath")
    rule = ("don't", "never", "only", "one rule", "if you", "you must", "always", "can't", "cover", "you have to")
    ri = next((i for i in range(len(sents)) if lens[i] <= 12 and any(k in sents[i].lower() for k in rule)), None)
    row("rule sentence found (<= 12 words)", "not found" if ri is None else f"at {where(ri)} %: {sents[ri][:50]}", ri is not None and where(ri) <= 30,
        "state the rule early, in one short sentence (word match is a heuristic - read it yourself)")
    row("short, finished last line", f"{lens[-1]} words: {sents[-1][:60]}", lens[-1] <= 16 and not sents[-1].endswith(("\u2026", "...")),
        "R1: the last line calls back the rule; end it, do not trail off")
    info("hook + twist", "not checkable from text: the twist has to be visible in ONE image, the hook is the rule object big in the first 2 s")
else:
    f = (secs / REF_SECONDS) if secs else 1.0
    SCALED = ("words", "sentences")          # only counts scale with length; medians, percentages and the
    print(f"  counts scaled by {f:.2f} for a {secs or REF_SECONDS:g} s film (ratios are compared as measured)")
    for k, (lo, hi) in RANGES[family].items():
        if k in SCALED:
            lo2, hi2, sl = lo * f, hi * f, SLACK[k] * f
        else:                                  # a median sentence or a % of short sentences is length-invariant
            lo2, hi2, sl = lo, hi, SLACK[k]
        row(k, f"{got[k]}  (samples {lo2:.0f} to {hi2:.0f})", lo2 - sl <= got[k] <= hi2 + sl)

    print("structure")
    if family == "world":
        row("opens 'In this world,'", sents[0][:60], low.startswith("in this world,"))
        ys = next((i for i, s in enumerate(sents) if s.lower().startswith("you see,")), None)
        row("'You see,' in the first 8 %", "absent" if ys is None else f"at {where(ys)} %", ys is not None and where(ys) <= 8)
        turn = next((i for i, s in enumerate(sents) if 32 <= where(i) <= 48 and re.match(r"(then|until|this|so the next|at (sunrise|noon|dawn|midnight|sunset)|one (day|night|morning))\b", s.lower()) and not s.lower().startswith("then there")), None)
        row("the turn at 34 to 43 %", "not found" if turn is None else f"at {where(turn)} %: {sents[turn][:50]}", turn is not None, "start the big event with Then / Until / This <day> / At sunrise")
        intro = next((i for i, s in enumerate(sents) if where(i) >= 8 and re.search(r"\b(my name is|and me,|gave me|my \w+ is|i always|i'm|i am)", s.lower())), None)
        info("narrator first speaks of themself", f"{'not found' if intro is None else f'at {where(intro)} %: ' + sents[intro][:50]}   (samples 12 to 27 %)")
        coda = next((i for i in range(len(sents) - 5, len(sents)) if i >= 0 and re.match(r"(and )?now\b|and every|he still|she still", sents[i].lower())), None)
        row("'Now ...' coda in the last lines", "not found" if coda is None else f"at {where(coda)} %: {sents[coda][:50]}", coda is not None, "close in the present tense with the new normal")
        row("short, finished last line", f"{lens[-1]} words (samples 4 to 14): {sents[-1][:60]}", lens[-1] <= 14 and not sents[-1].endswith(("\u2026", "...")), "the world family resolves; no cut-off ending")
        seen = {}
        for i, s in enumerate(sents):
            key = " ".join(words_of(s))
            if len(words_of(s)) >= 3: seen.setdefault(key, []).append(i)
        rep = [(k, v) for k, v in seen.items() if len(v) > 1 and where(v[-1]) - where(v[0]) >= 15]
        info("planted line repeated later", f"{('yes: ' + rep[0][0][:50]) if rep else 'none (2 of 8 samples repeat the mentor line word for word; the rest pay off an object or a detail)'}")
        tri = re.findall(r"\b(\w+), \1, \1\b", low); snd = re.findall(r"(?:^|[.!?] )(\w+)!", text)
        info("triple beats / sound words", f"{tri or '-'} / {snd or '-'}   (samples: 5 of 8 use one or both)")
        nick = re.search(r"nobody called me .{1,20} again|everyone calls me|calls? me|called me", low)
        info("nickname", f"{'yes' if nick else 'none (4 of 8 samples give the narrator a mocking nickname; 6 of 8 have them teased)'}")
    else:
        row("opens with 'I' + past tense", sents[0][:60], low.startswith("i "))
        row("ends on an unfinished sentence", sents[-1][-40:], text.rstrip().endswith(("\u2026", "...")), "the last sentence breaks off where the title would complete it")
        acc = len(re.findall(r"\b(accidentally|somehow|immediately|naturally|suddenly)\b", low))
        row("accident words (samples 4 to 6)", acc, acc >= 3)

print("uniqueness")
allowed, bad = 0, []
if os.path.exists(ngf):
    table = json.load(open(ngf))["hashes"]
    for g in grams(text):
        c = table.get(h(g))
        if c is None: continue
        if c > 1: allowed += 1
        else: bad.append(g)
elif os.path.isdir(sdir) and glob.glob(os.path.join(sdir, "*.md")):
    count = {}
    for f in glob.glob(os.path.join(sdir, "*.md")):
        for g in set(grams(body_of(f))): count[g] = count.get(g, 0) + 1
    for g in grams(text):
        if g in count: (bad.append(g) if count[g] == 1 else None); allowed += count[g] > 1
else:
    print("  CHECK no sample fingerprints found (lab/samples_ngrams.json); copy check skipped"); issues.append("copy check")
row("five-word runs shared with a sample", f"{len(bad)}{(': ' + '; '.join(bad[:6])) if bad else ''}  ({allowed} house phrases allowed)", not bad, "reword these")
USED = ["sens", "leo", "rex", "duke", "mia", "kai", "zara", "bubbles", "tank", "finch"]
hit = [n for n in USED if re.search(rf"\b{n}\b", low) and n not in allow]
row("names that look reused", hit or "none", not hit,
    "advisory only: this list is hand-written, the sample texts are not shipped, and the kit's own example film uses Leo. "
    "Reusing a name is legal - just know it. Use --allow-names to say you meant it.", warn_only=True)
print("RESULT:", "inside the ranges, nothing copied" if not issues else f"{len(issues)} to look at: " + ", ".join(issues),
      *( [f"| warnings: " + ", ".join(warnings)] if warnings else [] ))
