---
name: aleph-session
description: Unified past-session search, timeline/export/analytics (via cass for Claude Code/Codex/Cursor), and cwd-scoped Claude Code session lookup/relocation (with T3 thread tools noted); supersedes intersearch:{session-search,session-resume}.
user_invocable: true
---

# Aleph Session — Cross-Harness Session Search & Resume

Search, export, and analyze past coding-agent sessions via `cass` (`search` / `timeline` / `context` / `export` / `analytics` / `stats`), and locate or relocate resumable Claude Code sessions with their exact required working directory (`resume` / `relocate`).

## Mode Selection

| Mode | When to Use | Backing Tool |
|---|---|---|
| **`search`** (default) | "find sessions about X", "what did I work on?", "export transcript", "token/tool analytics" | `cass` >= 0.2.0 (`search`, `timeline`, `context`, `export`, `analytics`, `stats`) |
| **`resume`** | "which session worked on X?", "give me resumable session IDs + cwd" | `skills/session-resume/scripts/find-session.py` |
| **`relocate`** | "move this session to another directory so `claude --resume` finds it" | `skills/session-resume/scripts/move-session.sh` |

## Mode 1: `search` (Content, Timeline, Export & Analytics via `cass`)

1. **Pre-flight:** Verify `command -v cass` (requires `cass >= 0.2.0`; if missing, inform the user and stop).
2. **Ensure index freshness:** Check `cass health --json` (`state.index.stale`); if stale, run `cass index --full`.
3. **Run intent query:**
   - **Topic search:** `cass search "<query>" --robot --limit 10 --mode hybrid` (`hybrid` | `lexical` | `semantic`; filters: `--workspace <path>`, `--agent <slug>`, `--since <date>`, `--until <date>`).
   - **Timeline:** `cass timeline --since 7d --json --group-by day` (or `--today`, `--since <d> --until <d>`, `--source local|remote`).
   - **File context:** `cass context <path/to/file> --json --limit 5`.
   - **Export transcript:** `cass export <session-path> --format markdown|json|html`.
   - **Token/tool/model analytics & stats:** `cass analytics tokens|tools|models --days 30 --json` and `cass stats --json`.
   - **T3 threads:** `cass` does not index T3 Code threads; inspect T3 threads via host T3 thread tools when inside T3 Code.

## Mode 2: `resume` (Find Resumable Claude Code Sessions & Exact CWD)

Two verified facts (details in [session-storage.md](../session-resume/references/session-storage.md)):
1. **`claude --resume <id>` is cwd-scoped:** ALWAYS report the exact required `cwd` alongside every session ID — an ID alone fails from any other directory.
2. **Filter out subagent transcripts:** Only top-level `~/.claude/projects/<slugified-cwd>/*.jsonl` files are resumable; nested `<session-id>/` dirs are subagents.

Run the deterministic finder (never hand-roll `jq`/`rg` passes):

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/find-session.py" <project-term>
```

Flags: `--attribute` (rank by exact term hits for bead IDs/SHAs), `--days N`, `--list-live` (modified within 10 min), `--all`, `--json`. Warn the user before resuming live sessions or very large transcripts (>20 MB).

## Mode 3: `relocate` (Move a Session Between CWD Scopes)

Confirm the session is **idle** (not live/active), leave already-repo-scoped sessions alone unless explicitly asked, and preview with `--dry-run` first (the generated undo script `$HOME/.claude/session-move-undo-YYYYMMDD.sh` is the only automated recovery):

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/move-session.sh" <session-id> <target-cwd> --dry-run
```

## Legacy Compatibility

Supersedes `intersearch:session-search` and `intersearch:session-resume`.
