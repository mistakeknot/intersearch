"""Structural and contract tests for intersearch:aleph-session and legacy shims."""

from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent.parent
SKILLS_DIR = ROOT / "skills"


def test_aleph_session_and_shims_contract():
    plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert "./skills/aleph-session" in plugin["skills"]
    sdir = SKILLS_DIR / "aleph-session"
    full = sdir / "SKILL.md"
    compact = sdir / "SKILL-compact.md"
    full_text = full.read_text(encoding="utf-8")
    compact_text = compact.read_text(encoding="utf-8")
    assert len(full_text.encode("utf-8")) <= 5120
    assert len(compact_text.encode("utf-8")) <= 2048
    for tok in ("cass search", "find-session.py", "move-session.sh", "--dry-run", "cwd-scoped"):
        assert tok in full_text, f"aleph-session missing {tok!r}"
    for p in (full, compact):
        txt = p.read_text(encoding="utf-8")
        assert not re.search(r"/(?:home|Users|root)/[A-Za-z0-9._-]+/", txt)
        for target in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", txt):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            assert (p.parent / target).resolve().is_file(), f"Broken link in {p.name}: {target}"
    for shim in ("session-search", "session-resume"):
        stext = (SKILLS_DIR / shim / "SKILL.md").read_text(encoding="utf-8")
        assert len(stext.encode("utf-8")) <= 2048
        assert "intersearch:aleph-session" in stext
        assert "deprecated" in stext.lower()
