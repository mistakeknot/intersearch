---
name: session-search
description: Deprecated compatibility shim redirecting to intersearch:aleph-session (search mode).
user_invocable: true
---

# Session Search (Compatibility Shim)

> **Deprecated:** `intersearch:session-search` has been consolidated into **`intersearch:aleph-session`** (`search` mode). Load and follow `intersearch:aleph-session` instead.

## Minimal Inline Fallback

Verify `cass >= 0.2.0` is installed and fresh (`cass health --json` / `cass index --full`), then run `cass search "<query>" --robot --limit 10 --mode hybrid`, `cass timeline --since 7d --json`, `cass context <file> --json`, `cass export <path> --format markdown`, `cass analytics tokens|tools|models --days 30 --json`, or `cass stats --json`.
