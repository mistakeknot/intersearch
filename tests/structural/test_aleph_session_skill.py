"""Structural, contract, and behavioral tests for intersearch:aleph-session and move-session.sh."""

from pathlib import Path
import json
import os
import re
import subprocess
import time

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
    for tok in (
        "cass search",
        "cass export",
        "cass analytics",
        "cass stats",
        "find-session.py",
        "move-session.sh",
        "--dry-run",
        "cwd-scoped",
    ):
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


def test_move_session_dry_run_on_linux_and_dotted_paths(tmp_path: Path):
    """Verify move-session.sh works on Linux, slugifies dots/underscores like Claude Code, and rejects typos."""
    script = SKILLS_DIR / "session-resume" / "scripts" / "move-session.sh"
    projects_root = tmp_path / "projects"
    src_dir = projects_root / "-tmp-src-proj"
    src_dir.mkdir(parents=True)
    sid = "11111111-2222-3333-4444-555555555555"
    src_file = src_dir / f"{sid}.jsonl"
    src_file.write_text('{"type":"user"}\n', encoding="utf-8")
    # Age file beyond BUSY_SECONDS (120s)
    old_ts = time.time() - 600
    os.utime(src_file, (old_ts, old_ts))

    target_cwd = tmp_path / ".t3" / "my_workspace"
    target_cwd.mkdir(parents=True)
    expected_slug = re.sub(r"[^A-Za-z0-9]", "-", str(target_cwd))

    env = {"PATH": os.environ["PATH"], "HOME": str(tmp_path), "CLAUDE_PROJECTS_ROOT": str(projects_root)}
    proc = subprocess.run(
        ["bash", str(script), sid, str(target_cwd), "--dry-run"],
        env=env,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert proc.returncode == 0, f"dry-run failed: {proc.stderr}"
    assert f"to      : {projects_root / expected_slug}" in proc.stdout
    assert src_file.exists(), "dry-run must not move file"

    # Unknown flag (e.g. typo --dryrun) must fail cleanly and NOT move file
    bad = subprocess.run(
        ["bash", str(script), sid, str(target_cwd), "--dryrun"],
        env=env,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert bad.returncode != 0
    assert src_file.exists(), "unknown flag must not move file"
