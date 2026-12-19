---
name: session-resume
description: Deprecated compatibility shim redirecting to intersearch:aleph-session (resume/relocate mode).
user_invocable: true
---

# Session Resume (Compatibility Shim)

> **Deprecated:** `intersearch:session-resume` has been consolidated into **`intersearch:aleph-session`** (`resume` / `relocate` modes). Load and follow `intersearch:aleph-session` instead. `scripts/find-session.py` and `scripts/move-session.sh` remain active here.

## Minimal Inline Fallback

Always report both session ID and required `cwd` (`claude --resume <id>` is cwd-scoped). Run `python3 "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/find-session.py" <term>` to locate resumable sessions and `bash "${CLAUDE_PLUGIN_ROOT}/skills/session-resume/scripts/move-session.sh" <id> <target-cwd> --dry-run` before relocating.
