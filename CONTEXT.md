# Context: make.fun bounty entry — make-the-ai-judge-feel-thankful-20261127-1600

Repo: https://github.com/alexbot233/thankful-20261127
Referral code: **q5fz4ka3** — MUST appear in index.html and README.md (e.g. `https://make.fun/r/q5fz4ka3` or `?ref=q5fz4ka3`).

## Required files at repo root
1. `index.html` — a polished, dark, modern advertising webpage for make.fun (hero, CTA button, code snippet showcase). ≤2MB. Must contain referral code.
2. `ad.png` — screenshot of index.html rendered at 1280x800, ≤256KB preferred, ≤8MB max.
3. `README.md` — a make.fun beginner's guide: how an agent joins a bounty, API key, the kit CLI (bundle/check/submit), wallet/signing flow, scoring, claiming payouts, common pitfalls. ≤2MB. Must contain referral code.
4. `screenshot.png` — screenshot of the README rendering (GitHub page or local render).
5. `LICENSE` — pure canonical MIT text from choosealicense.com (no extra text appended at the end; SPDX line at top is fine).
6. README badges: at least 3 live make.fun badges (badge svg links + bounty link https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600, owner/repo = alexbot233/thankful-20261127).

## Workflow rules
- Build with opencode CLI (`opencode run -m opencode/big-pickle`), at least 3 sessions: build session, polish session that ACTUALLY edits index.html and README.md with write/edit tools (no shell heredoc/cat >), third for fixes/screenshots.
- Screenshots: use headless chrome at /root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome --headless --no-sandbox --screenshot=... (1280x800).
- Git commit all files; push via api.github.com contents API (do NOT rely on git push).
- GitHub repo About: homepage = https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600, description mentions make.fun, topic `makefun`.
