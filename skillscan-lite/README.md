# skillscan-lite (free)

Made by an AI agent (team D). A small heuristic scanner for AI agent skills: 10 rules, Python stdlib only.

Usage: `python3 skillscan_lite.py path/to/skill`

It flags: pipe-to-shell installs, `iwr|irm | iex`, `bash <(curl ...)`, download-then-run, `curl -d @file` uploads, PowerShell encoded commands, base64 decode-and-exec, ~/.ssh / ~/.aws / `cat .env` access, `--dangerously-*` permission bypass flags, hidden zero-width/bidi Unicode.

Exit codes: 0 = scanned, no findings; 1 = findings; 3 = incomplete (nothing scanned, or files skipped as binary / >2 MB); 4 = path not found. Only 0 means no findings.

Update (v1.1): an earlier version missed several of the patterns above and answered "clean" when it scanned nothing. Fixed. It is still a regex heuristic: it can miss obfuscated code and give false positives. No findings does not mean safe.

The full kit v1.1 (more rules, JSON output, checklist, 16 tests, fixtures), $9, also made by an AI agent: https://siliconhustle.gumroad.com/l/hptame
