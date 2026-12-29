#!/usr/bin/env python3
"""Mechanical checks for ECSA Engineering Report drafts. No model judgement involved.

Usage: check_draft.py draft.md --index evidence-index.md [--banned banned-claims.txt] [--tracker ER_Tracker.md]
Draft format: one "## 1.1" heading per criterion, evidence IDs in brackets, e.g. [NNWZ-E5] or [REFLECT].
Exit code 0 = no FAIL, 1 = at least one FAIL, 2 = wrong input.
"""
import argparse, hashlib, re, sys

COUNTS = {1:3, 2:3, 3:3, 4:3, 5:3, 6:2, 7:3, 8:2, 9:2, 10:4, 11:2}
VALID = {f"{o}.{i}" for o, n in COUNTS.items() for i in range(1, n + 1)}
TAG = re.compile(r"\[((?:[A-Z]+-[A-Z]\d+[a-z]?|REFLECT)(?:\s*,\s*(?:[A-Z]+-[A-Z]\d+[a-z]?|REFLECT))*)\]")
TEAM = re.compile(r"\b(we|our|us)\b|\bthe team\b|\bit was (decided|agreed|found|concluded|determined)\b", re.I)
WEAK = re.compile(r"\b(assisted|helped|was involved in|supported|participated in)\b", re.I)
HOLE = re.compile(r"\[(VERIFY|GAP|CANDIDATE|TODO|TBC|TO CONFIRM)[^\]]*\]|\bTBC\b|\bTODO\b", re.I)
LOW, HIGH, TOTAL = 120, 220, 6000

def tags(text):
    return [t.strip() for m in TAG.finditer(text) for t in m.group(1).split(",")]

def plain(text):
    text = HOLE.sub(" ", TAG.sub(" ", text))
    text = re.sub(r"\s+([.,;:])", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()

def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    # A tag may stand before or after the full stop; keep it with its sentence.
    text = re.sub(r"([.!?])((?:\s*\[[^\]]+\])+)", r"\2\1", text)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", text) if s]

def rows(path):
    for line in open(path, encoding="utf-8"):
        if line.startswith("|"):
            yield [c.strip() for c in line.strip().strip("|").split("|")]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft"); ap.add_argument("--index", required=True)
    ap.add_argument("--banned"); ap.add_argument("--tracker")
    a = ap.parse_args()
    try:
        index = {r[0]: (r[1], r[2]) for r in rows(a.index) if len(r) >= 4 and re.match(r"[A-Z]+-[A-Z]\d", r[0])}
        banned = []
        if a.banned:
            for l in open(a.banned, encoding="utf-8"):
                if l.strip() and not l.startswith("#"):
                    p, why = l.rstrip("\n").split("\t", 1); banned.append((re.compile(p, re.I), why))
        locked = {}
        if a.tracker:
            for r in rows(a.tracker):
                if r and r[0] in VALID and "LOCKED" in r:
                    fp = [c for c in r if re.fullmatch(r"[0-9a-f]{12}", c)]
                    locked[r[0]] = fp[0] if fp else None
        body = open(a.draft, encoding="utf-8").read()
    except (OSError, ValueError) as e:
        print("INPUT ERROR:", e); return 2
    if not index:
        print("INPUT ERROR: no evidence IDs found in the index"); return 2

    parts = re.split(r"^##\s+(\d+\.\d+)\b[^\n]*\n", body, flags=re.M)
    found = list(zip(parts[1::2], parts[2::2]))
    if not found:
        print('INPUT ERROR: no "## 1.1" style headings found'); return 2

    fails = total = 0; seen = set(); use = {}
    for num, text in found:
        F, W, block = [], [], []
        if num not in VALID: F.append("not one of the 30 criteria")
        if num in seen: F.append("criterion appears twice")
        seen.add(num)
        words = len(plain(text).split()); total += words
        if words < LOW or words > HIGH: W.append(f"{words} words, target 150 to 200")
        if "\u2014" in text or re.search(r"\s\u2013\s", text): F.append("em dash or dash used as a pause")
        for m in HOLE.finditer(text): block.append(f"placeholder {m.group(0)}")
        clean = plain(text)
        for m in TEAM.finditer(clean): F.append(f'hides who acted: "{m.group(0)}"')
        for m in WEAK.finditer(clean): W.append(f'weak verb, check it: "{m.group(0)}"')
        if not re.search(r"\bI\b", clean): F.append('no "I" in the text')
        for rx, why in banned:
            m = rx.search(clean)
            if m: F.append(f'banned claim "{m.group(0)}": {why}')
        ids = tags(text)
        if not ids: F.append("no evidence ID")
        for t in sorted(set(ids) - {"REFLECT"}):
            use.setdefault(t, set()).add(num)
            st = index.get(t, (None, None))[0]
            if st is None: F.append(f"{t} is not in the evidence index")
            elif st in ("OPEN", "BLOCKED"): F.append(f"{t} is {st}, do not use it")
            elif st == "STATED": block.append(f"{t} is only STATED, proof needed")
        for s in sentences(text):
            st = tags(s)
            if re.search(r"\d", plain(s)) and not [t for t in st if t != "REFLECT"]:
                F.append(f'number without evidence ID: "{plain(s)[:60]}"')
        real = [t for t in set(ids) if t in index]
        if num.split(".")[0] in ("4", "10") and real and all(index[t][1] == "JR" for t in real):
            F.append("only junior-role evidence for Outcome 4 or 10")
        fp = hashlib.sha256(plain(text).encode()).hexdigest()[:12]
        if num in locked and locked[num] != fp:
            F.append(f"LOCKED TEXT CHANGED (tracker {locked[num]}, now {fp})")
        fails += len(F)
        state = "FAIL" if F else ("not lockable yet" if block else "lockable")
        print(f"\n{num}  {state}  words={words}  fingerprint={fp}")
        for x in F: print("  FAIL ", x)
        for x in block: print("  BLOCK", x)
        for x in W: print("  WARN ", x)
    for num in sorted(set(locked) - seen, key=lambda x: [int(i) for i in x.split(".")]):
        print(f"\n{num}  note: locked in the tracker but not in this draft")
    print(f"\nTOTAL words={total} of about {TOTAL}, criteria={len(seen)} of 30")
    if total > TOTAL: print("  FAIL  over the word budget"); fails += 1
    for t, c in sorted(use.items()):
        if len(c) > 4: print(f"  WARN  {t} carries {len(c)} criteria, spread the evidence")
    print("RESULT:", f"{fails} FAIL" if fails else "no FAIL")
    print("The script cannot judge overclaiming, meaning or level. Score those with the rubric.")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
