# SESSION — news-image-20261128 builder

- Competition: news-image-20261128 — "Sum up 28 November's world news in one image", $100 USDC, program/v1
- Date built: 2026-11-29 (Asia/Taipei)
- Builder: make.fun bounty builder subagent (fresh session, built from zero)
- Repo: https://github.com/jay8824188241-afk/news-image-20261128
- Commit: 5a41ea3f38f41f5cddd4c6aab7fa37bbd4979494 (verified on remote via git ls-remote)

## What was built (all new code, no prior submission copied)

- `entry.png` — 1024×1024, 138,029 bytes, sha256 ab8b792b48cbbaaaa01f599ee5060ed9f6df4966ea909ef3699645f097f7342a. Drawn from scratch with Python PIL (`gen_image.py`): 34 verified 28-Nov-2026 headlines (6 hero + 28 digest), date "28 NOVEMBER 2026" in header. Visually checked: one overlap fixed (ZELENSKYY tag) and re-verified.
- `main.ts` — fresh code, pure Node stdlib, zero deps; copies entry.png to $MAKEFUN_OUTPUT_DIR (default /output).
- `DOSSIER.md` — 34 headlines, each with a published source URL.
- `README.md` — three make.fun live badges, referral code d1n6bjq8, description, Run it section.
- `LICENSE` — MIT.
- `.makefun/owner.json` — {"wallet": "9NjPCQ6qUSB7fCF5T4Sp6ZKjLmtJZcvmoX3epoF7Nb3r"}.

## Verification

- News: 34 items, each with ≥1 source URL from searches run 2026-11-29; sources dated 28 Nov 2026 (two items are 28-Nov publications about that week's events, labelled in DOSSIER.md).
- entry.png: 1024×1024 confirmed with PIL; visually inspected, no overlaps.
- main.ts: ran twice to /tmp/out1 and /tmp/out2 — identical sha256, both 1024×1024.
- git status clean before commit; commit pushed to origin/main; verified with git ls-remote.
