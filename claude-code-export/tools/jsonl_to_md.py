"""Convert Claude Code .jsonl transcripts to Markdown, one file per session.

Usage: python jsonl_to_md.py <raw projects dir> <output dir>
Keeps every user message, assistant reply and tool call. Tool results longer
than MAX_RESULT characters are shortened; the cut is marked. Secrets are
replaced with [REDACTED]. Lines that do not parse are listed in parse_errors.txt.
"""
import json, os, re, sys, glob

MAX_RESULT = 6000
MAX_INPUT = 20000

SECRET_PATTERNS = [
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S), "[REDACTED]"),
    (re.compile(r"\b(sk-ant-[A-Za-z0-9_\-]{10,}|sk-[A-Za-z0-9_\-]{20,})"), "[REDACTED]"),
    (re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}"), "[REDACTED]"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}"), "[REDACTED]"),
    (re.compile(r"\b(AKIA|ASIA)[A-Z0-9]{16}\b"), "[REDACTED]"),
    (re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"), "[REDACTED]"),
    (re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"), "[REDACTED]"),
    (re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"), "[REDACTED]"),
    (re.compile(r"(?i)(authorization:\s*(bearer|basic|token)\s+)[A-Za-z0-9._~+/=\-]{12,}"), r"\1[REDACTED]"),
    (re.compile(r"(?i)\b((?:api[_-]?key|secret|token|password|passwd|access[_-]?key|client[_-]?secret)[\"']?\s*[:=]\s*[\"']?)([A-Za-z0-9._~+/=\-]{8,})"), r"\1[REDACTED]"),
    (re.compile(r"(https?://)[^/\s:@]+:[^/\s@]+@"), r"\1[REDACTED]@"),
]

def redact(text):
    n = 0
    for pat, rep in SECRET_PATTERNS:
        text, k = pat.subn(rep, text)
        n += k
    return text, n

def fence(text):
    ticks = "```"
    while ticks in text:
        ticks += "`"
    return f"{ticks}\n{text}\n{ticks}"

def shorten(text, limit):
    if len(text) <= limit:
        return text
    head, tail = text[: limit * 2 // 3], text[-limit // 3:]
    return f"{head}\n\n[... SHORTENED: {len(text) - len(head) - len(tail)} characters removed here; full text in the raw .jsonl ...]\n\n{tail}"

def block_text(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        out = []
        for b in c:
            if isinstance(b, dict):
                if b.get("type") == "text":
                    out.append(b.get("text", ""))
                elif b.get("type") == "image":
                    out.append("[image]")
                else:
                    out.append(json.dumps(b, ensure_ascii=False))
            else:
                out.append(str(b))
        return "\n".join(out)
    return json.dumps(c, ensure_ascii=False)

def convert(path, out_dir, err):
    sid = os.path.basename(path)[:-6]
    proj = os.path.basename(os.path.dirname(path))
    lines, stats = [], {"user": 0, "assistant": 0, "tool_use": 0, "tool_result": 0, "shortened": 0, "redactions": 0, "bad": 0, "summaries": 0}
    first = last = None
    for i, raw in enumerate(open(path, encoding="utf-8"), 1):
        try:
            d = json.loads(raw)
        except Exception as e:
            stats["bad"] += 1
            err.write(f"{path}:{i}: {e}\n")
            continue
        ts = d.get("timestamp", "")
        if ts:
            first = first or ts
            last = ts
        t = d.get("type")
        if t not in ("user", "assistant"):
            continue
        msg = d.get("message") or {}
        content = msg.get("content")
        side = "sidechain " if d.get("isSidechain") else ""
        if t == "user":
            if d.get("isCompactSummary"):
                stats["summaries"] += 1
                lines.append(f"\n## Context summary ({ts})\n\n" + block_text(content))
                continue
            blocks = content if isinstance(content, list) else [{"type": "text", "text": content or ""}]
            for b in blocks:
                if not isinstance(b, dict):
                    continue
                if b.get("type") == "tool_result":
                    stats["tool_result"] += 1
                    txt = block_text(b.get("content"))
                    s = shorten(txt, MAX_RESULT)
                    stats["shortened"] += s != txt
                    flag = " (error)" if b.get("is_error") else ""
                    lines.append(f"\n**Tool result{flag}** `{b.get('tool_use_id','')}`\n\n" + fence(s))
                elif b.get("type") == "text":
                    stats["user"] += 1
                    who = "System/harness text" if d.get("isMeta") else "User"
                    lines.append(f"\n## {who} {side}({ts})\n\n" + b.get("text", ""))
                elif b.get("type") == "image":
                    lines.append(f"\n## User {side}({ts})\n\n[image attached]")
        else:
            for b in content or []:
                if not isinstance(b, dict):
                    continue
                bt = b.get("type")
                if bt == "text":
                    stats["assistant"] += 1
                    lines.append(f"\n## Claude {side}({ts})\n\n" + b.get("text", ""))
                elif bt == "tool_use":
                    stats["tool_use"] += 1
                    inp = json.dumps(b.get("input", {}), indent=2, ensure_ascii=False)
                    s = shorten(inp, MAX_INPUT)
                    stats["shortened"] += s != inp
                    lines.append(f"\n**Tool call: {b.get('name')}** `{b.get('id','')}`\n\n" + fence(s))
                elif bt == "thinking" and b.get("thinking"):
                    lines.append(f"\n<details><summary>Claude thinking</summary>\n\n{b['thinking']}\n\n</details>")
    body, n = redact("\n".join(lines))
    stats["redactions"] = n
    head = (f"# Session {sid}\n\n- Project folder: `{proj}`\n- First record: {first}\n- Last record: {last}\n"
            f"- User text blocks: {stats['user']}, Claude text blocks: {stats['assistant']}, tool calls: {stats['tool_use']}, "
            f"tool results: {stats['tool_result']}, shortened blocks: {stats['shortened']}, redactions: {n}, unparsed lines: {stats['bad']}\n")
    os.makedirs(os.path.join(out_dir, proj), exist_ok=True)
    out = os.path.join(out_dir, proj, f"{sid}.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write(head + body + "\n")
    return out, stats

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, "parse_errors.txt"), "w") as err:
        for p in sorted(glob.glob(os.path.join(src, "**", "*.jsonl"), recursive=True)):
            out, st = convert(p, dst, err)
            print(out, st)
