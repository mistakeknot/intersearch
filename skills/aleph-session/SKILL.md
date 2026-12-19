---
name: aleph-session
description: Unified past-session search, timeline/file analytics (via cass), and cwd-scoped session lookup/relocation across Claude Code, Codex, and T3; supersedes intersearch:{session-search,session-resume}.
user_invocable: true
---

# Aleph Session — Cross-Harness Session Search & Resume

Search past coding-agent sessions across providers (`search` / `timeline` / `context`) and locate or relocate resumable Claude Code sessions with their exact required working directory (`resume` / `relocate`).

## Mode Selection

| Mode | When to Use | Backing Tool |
|---|---|---|
| **`search`** (default) | "find sessions about X", "what did I work on?", "who touched file Y?" | `cass` >= 0.2.0 (`search`, `timeline`, `context`) |
| **`resume`** | "which session worked on X?", "give me resumable session IDs + cwd" | `skills/session-resume/scripts/find-session.py` |
| **`relocate`** | "move this session to another directory so `claude --resume` finds it" | `skills/session-resume/scripts/move-session.sh` |

## Mode 1: `search` (Content, Timeline & File Analytics via `cass`)

1. **Pre-flight:** Verify `command -v cass` (requires `cass >= 0.2.0`; if missing, inform the user and stop rather than silently falling back).
2. **Ensure index freshness:** Check `cass health --json` (`state.index.stale`); if stale, run `cass index --full`.
3. **Run intent query:**
   - **Topic search:** `cass search "<query>" --robot --limit 10 --mode hybrid` (modes: `hybrid`, `lexical`, `semantic`; filters: `--workspace <path>`, `--agent <slug>`, `--since <date>`, `--until <date>`).
   - **Timeline:** `cass timeline --since 7d --json --group-by day` (or `--today`, `--since <d> --until <d>`, `--source local|remote`).
   - **File context:** `cass context <path/to/file> --json --limit 5`.
   - **Codex & T3 sessions:** Filter with `--agent <slug>` (e.g. `claude_code`, `codex`) or inspect T3 threads via T3 thread tools when inside T3 Code.

## Mode 2: `resume` (Find Resumable Sessions & Exact CWD)

Two verified facts (details in [session-storage.md](../session-resume/references/session-storage.md)):
1. **`claude --resume <id>` is cwd-scoped:** ALWAYS report the exact required `cwd` alongside every session ID — an ID alone fails with `No conversation found with session ID` from any other directory.
2. **Filter out subagent transcripts:** Only top-level `~/.claude/projects/<slugified-cwd>/*.jsonl` files are resumable sessions; nested `<session-id>/` dirs are subagents.

Run the deterministic finder (never hand-roll `jq`/`rg` passes):

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/find-session.py" <project-term>
```

Flags: `--attribute` (rank by exact term hits for bead IDs / commit SHAs when session titles mislead), `--days N`, `--list-live` (modified in last 10 min), `--all` (include subagents), `--json`.

## Mode 3: `relocate` (Move a Session Between CWD Scopes)

Always preview with `--dry-run` first, then run without `--dry-run` (moves both `<id>.jsonl` and companion `<id>/` dir and appends an undo entry to `$HOME/.claude/session-move-undo-YYYYMMDD.sh`):

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/move-session.sh" <session-id> <target-cwd> --dry-run
```

## Legacy Compatibility

Supersedes `intersearch:session-search` and `intersearch:session-resume`.
