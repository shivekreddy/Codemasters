# Coverage report (2026-12-29)

## Where this export comes from

This export was made inside a **Claude Code cloud session** (a Linux container), not on your own PC.
Config folder found: `/root/.claude` (CLAUDE_CONFIG_DIR not set). Export folder: `/root/claude-code-export`.
Claude Code sessions you ran **on your own computer** (for example on Windows under
`%USERPROFILE%\.claude`) are not in this container and are **not** covered. Run the same steps there
(the converter `tools/jsonl_to_md.py` works on any OS) if you want those archived too.

## Sessions

| | Count | Notes |
|---|---|---|
| Projects found | 1 | `-home-user-Codemasters` |
| Sessions (.jsonl) found | 1 | `e8850c13-fe53-57d1-9e3d-5bbc037c80c5`, 2026-11-30 to 2026-12-29 |
| Subagent transcripts | 0 | no `subagents/` folders exist |
| Memory files | 0 | none exist |
| Sessions copied | 1 | re-copied at the end so it includes this export work up to the copy time |
| Sessions converted to Markdown | 1 | 0 lines failed to parse (`transcripts/parse_errors.txt`) |
| Sessions read in full | 0 of 1, see below | |

**What "read" means here.** The transcript is about 36 MB (3.9 MB as Markdown, about a million
tokens), too large to read in full. For HANDOVER.md I read **every user message in full**, the
**errors and problem sections of all 11 context summaries** (the summaries Claude wrote when the
conversation was compacted), and the repository (git log, branches, status, file layout, CLAUDE.md,
pyproject). The middle of the work is known through those summaries, not from every tool output line.

## Files copied (raw/)

| Item | Status |
|---|---|
| projects/ | copied (1 .jsonl, 2 tool-result files, 1 ccr-tip.json) |
| skills/ | copied (681 files, includes `.trash` with your own powerfactory-engineer and ecsa-submission-helper skills) |
| plugins/synced/ | copied (731 files; your synced plugin skills, e.g. powerfactory-engineer) |
| uploads/ | copied (9 files you attached in the session: DNV reports, plot spec, brief) |
| launcher-settings.json | copied (permissions, hooks, enabled plugins; no tokens) |
| history.jsonl, plans/, CLAUDE.md (global), agents/, commands/, settings.json, settings.local.json | **do not exist** in this container |

**Not copied on purpose:** `.credentials.json`, `sessions/*.key`, `~/.claude.json` (account ID and OAuth
account details), backups of `.claude.json`, caches, shell snapshots, `rm-guard`, `file-history`,
`session-env`.

Verification: `VERIFY.txt` (file counts, byte sizes and SHA-256 per item).

## Outputs

- `INVENTORY.md`: every project and session with path, dates and message counts.
- `transcripts/<project>/<session>.md`: readable transcript; 121 long tool inputs or outputs shortened, each
  marked `[... SHORTENED: n characters removed here ...]`.
- `projects/-home-user-Codemasters/HANDOVER.md`, `AGENTS.md` (draft), `CLAUDE.md.original`.
- `tools/jsonl_to_md.py`: the converter.

## Secrets

All Markdown files were passed through the redaction rules (API keys, GitHub tokens, AWS keys, Slack
tokens, JWTs, bearer headers, private keys, `password=`/`token=` style values, credentials in URLs).
A direct search of the raw transcript found no real secret; the only matches were the regex patterns in
the converter itself. Your e-mail address, user names and Windows paths (e.g. `C:\Users\SHIRED\...`)
and client and project names are **not** redacted; they are not secrets but are personal or confidential.

**WARNING: the files under `raw/` are unredacted copies and may still contain secrets or confidential
client data (the uploads are client reports). Do not upload `raw/` to ChatGPT, Codex or any other
service.** Share only the Markdown files, and review them first.

## Missing or not done

- Sessions on your own computer: not reachable from here.
- This cloud container is temporary. `/root/claude-code-export` disappears when the session ends; download
  the zip sent in the chat (redacted Markdown only).
