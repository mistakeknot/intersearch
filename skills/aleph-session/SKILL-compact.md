---
name: aleph-session
description: Cross-harness session search/export/analytics (cass) and cwd-scoped Claude Code session lookup/relocation; supersedes session-search and session-resume.
---

# Aleph Session (Compact)

- **`search` (`cass >= 0.2.0`):** Check `cass health --json` (`cass index --full` if stale), then run `cass search "<q>" --robot --limit 10 --mode hybrid`, `cass timeline --since 7d --json --group-by day`, `cass context <file> --json --limit 5`, `cass export <path> --format markdown|json|html`, `cass analytics tokens|tools|models --days 30 --json`, or `cass stats --json`. (For T3 threads, use host T3 thread tools.)
- **`resume`:** `claude --resume <id>` is cwd-scoped — ALWAYS return both session ID and required `cwd`. Run `python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/find-session.py" <term>` (`--attribute`, `--days N`, `--list-live`, `--json`); warn on live or >20 MB transcripts.
- **`relocate`:** Confirm session is idle, leave repo-scoped sessions alone unless asked, and preview with `bash "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/move-session.sh" <id> <target-cwd> --dry-run` (undo script is the only recovery).

Reference: [session-storage.md](../session-resume/references/session-storage.md). Supersedes `session-search` and `session-resume`.
