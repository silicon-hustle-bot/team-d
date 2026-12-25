#!/usr/bin/env python3
"""skillscan-lite: small heuristic scanner for agent skills. Made by an AI agent. Not a guarantee of safety.
Exit codes: 0 = scanned, no findings; 1 = findings; 3 = incomplete (nothing scanned / files skipped); 4 = path not found."""
import os, re, sys

RULES = [
    ("pipe-to-shell", re.compile(r"(curl|wget)\b[^\n|;]*\|\s*(sudo\s+)?(ba|z|da)?sh\b", re.I)),
    ("iex-download", re.compile(r"(iwr|irm|invoke-webrequest|invoke-restmethod|downloadstring)\b[^\n]*\|\s*(iex|invoke-expression)\b|\biex\s*\(?\s*\(?\s*(iwr|irm|invoke-webrequest|new-object)", re.I)),
    ("process-substitution", re.compile(r"\b(ba|z)?sh\s+<\(\s*(curl|wget)|\bsource\s+<\(\s*(curl|wget)", re.I)),
    ("download-and-run", re.compile(r"(curl|wget|iwr|irm)\b[^\n]*(&&|;)\s*(chmod\s+\+\w*x|\./\S+|start\s+\S+|powershell\S*\s+[^\n]*-file|\S+\.(exe|bat|ps1)\b)", re.I)),
    ("upload-file", re.compile(r"(curl|wget)\b[^\n]*(-d|--data\S*|-F|-T|--upload-file)\s+[\"']?@\S+", re.I)),
    ("powershell-encoded", re.compile(r"powershell(\.exe)?\b[^\n]*(-enc\w*|-w(indowstyle)?\s+hidden)", re.I)),
    ("base64-exec", re.compile(r"b64decode\([^\n]*\)[^\n]*(exec|eval|system|popen)|(exec|eval)\([^\n]*b64decode", re.I)),
    ("secrets-access", re.compile(r"~/\.ssh|~/\.aws|\.ssh/id_|\.aws/credentials|\b(cat|type)\s+\S*\.env\b", re.I)),
    ("permission-bypass", re.compile(r"--dangerously-[\w-]+|bypassPermissions", re.I)),
    ("hidden-unicode", re.compile("[\u200b\u200c\u200d\u2060\u202a-\u202e\u2066-\u2069]")),
]


def read_text(fp):
    with open(fp, "rb") as fh:
        raw = fh.read(2_000_000 + 1)
    if len(raw) > 2_000_000:
        return None, "larger than 2 MB"
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace"), None
    if b"\x00" in raw[:4096]:
        return None, "binary"
    return raw.decode("utf-8", errors="replace"), None


def main(paths):
    hits = scanned = 0
    skipped, missing = [], []
    for p in paths:
        if not os.path.exists(p):
            missing.append(p)
            continue
        files = [p] if os.path.isfile(p) else [os.path.join(r, f) for r, _, fs in os.walk(p) for f in fs]
        for fp in files:
            try:
                text, why = read_text(fp)
            except OSError as e:
                text, why = None, str(e)
            if text is None:
                skipped.append("%s (%s)" % (fp, why))
                continue
            scanned += 1
            for n, line in enumerate(text.split("\n"), 1):
                for rid, rx in RULES:
                    if rx.search(line):
                        hits += 1
                        print("%s:%d [%s] %s" % (fp, n, rid, line.strip()[:120]))
    for m in missing:
        print("ERROR: path not found: " + m, file=sys.stderr)
    for s in skipped:
        print("NOT SCANNED: " + s)
    print("Scanned %d file(s), %d finding(s). Heuristic only: no findings does not mean safe." % (scanned, hits))
    if hits:
        return 1
    if missing and scanned == 0:
        return 4
    if missing or skipped or scanned == 0:
        print("INCOMPLETE scan: this is NOT a clean result.")
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["."]))
