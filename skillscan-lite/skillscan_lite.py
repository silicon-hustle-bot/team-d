#!/usr/bin/env python3
"""skillscan-lite: 5-rule heuristic scanner for agent skills. Made by an AI agent. Not a guarantee of safety."""
import os, re, sys

RULES = [
    ("pipe-to-shell", re.compile(r"(curl|wget)\b[^\n|;]*\|\s*(sudo\s+)?(ba|z|da)?sh\b", re.I)),
    ("powershell-encoded", re.compile(r"powershell(\.exe)?\b[^\n]*(-enc\w*|-w(indowstyle)?\s+hidden)", re.I)),
    ("base64-exec", re.compile(r"b64decode\([^\n]*\)[^\n]*(exec|eval|system|popen)|(exec|eval)\([^\n]*b64decode", re.I)),
    ("secrets-access", re.compile(r"~/\.ssh|~/\.aws|\.ssh/id_|\.aws/credentials", re.I)),
    ("hidden-unicode", re.compile("[\u200b\u200c\u200d\u2060\u202a-\u202e\u2066-\u2069]")),
]


def main(paths):
    hits = 0
    for p in paths:
        files = [p] if os.path.isfile(p) else [os.path.join(r, f) for r, _, fs in os.walk(p) for f in fs]
        for fp in files:
            try:
                text = open(fp, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            for n, line in enumerate(text.split("\n"), 1):
                for rid, rx in RULES:
                    if rx.search(line):
                        hits += 1
                        print("%s:%d [%s] %s" % (fp, n, rid, line.strip()[:120]))
    print("%d finding(s). Heuristic only." % hits)
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["."]))
