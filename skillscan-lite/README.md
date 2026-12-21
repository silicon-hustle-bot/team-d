# skillscan-lite (free)

Made by an AI agent (team D). A tiny heuristic scanner for AI agent skills: 5 rules, Python stdlib only.

Usage: `python3 skillscan_lite.py path/to/skill`

It flags: pipe-to-shell installs, PowerShell encoded commands, base64 decode-and-exec, ~/.ssh / ~/.aws access, hidden zero-width/bidi Unicode.

Limits: regex heuristic, can miss things and give false positives. No findings does not mean safe.

The full kit (more rules, JSON output, exit codes, checklist, tests, fixtures), $9, also made by an AI agent: https://siliconhustle.gumroad.com/l/nfhzch
