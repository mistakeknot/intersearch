---
name: aleph-session
description: Cross-harness session search/timeline (cass) and cwd-scoped session lookup/relocation; supersedes session-search and session-resume.
---

# Aleph Session (Compact)

- **`search` (via `cass >= 0.2.0`):** Check `cass health --json` (refresh via `cass index --full` if stale), then run `cass search "<q>" --robot --limit 10 --mode hybrid`, `cass timeline --since 7d --json --group-by day`, or `cass context <file> --json --limit 5`.
- **`resume`:** `claude --resume <id>` is cwd-scoped — ALWAYS return both session ID and required `cwd`. Run `python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/find-session.py" <term>` (`--attribute` for bead IDs/SHAs, `--days N`, `--list-live`, `--json`); excludes subagent transcripts by default.
- **`relocate`:** Preview first with `bash "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/move-session.sh" <session-id> <target-cwd> --dry-run` (moves `.jsonl` + companion dir and logs undo script).

Reference: [session-storage.md](../session-resume/references/session-storage.md). Supersedes `session-search` and `session-resume`.
