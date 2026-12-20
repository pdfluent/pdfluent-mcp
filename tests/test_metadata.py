"""The version lives in five places; a release that bumps four of them must fail here."""

import json
from pathlib import Path
import re

import pdfluent_mcp

ROOT = Path(__file__).resolve().parent.parent


def test_versions_agree():
    version = pdfluent_mcp.__version__
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert re.search(rf'^version = "{re.escape(version)}"$', pyproject, re.M)
    server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
    # `version` is the registry entry's own number and may be ahead of the package: the registry
    # refuses a re-publish of a version, so an entry-only change (such as adding the hosted remote)
    # bumps it alone. The install pins track the package published on PyPI, which `pyproject` names.
    entry = tuple(int(n) for n in server["version"].split("."))
    assert entry >= tuple(int(n) for n in version.split(".")), "the registry entry must never go below the package"
    assert server["packages"][0]["version"] == version
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    assert plugin["version"] == version
    assert plugin["mcpServers"]["pdfluent"]["args"] == [f"pdfluent-mcp=={version}"]
    # The Open Plugins layout (Cursor Directory) reads the server from .mcp.json and skills from skills/.
    open_plugins = json.loads((ROOT / ".mcp.json").read_text(encoding="utf-8"))
    assert open_plugins["mcpServers"]["pdfluent"] == plugin["mcpServers"]["pdfluent"]
    assert plugin["skills"] == "./skills" and (ROOT / "skills/pdfluent/SKILL.md").is_file()
    # The Cursor Marketplace manifest pins the same server and reuses the same skills.
    cursor = json.loads((ROOT / ".cursor-plugin/plugin.json").read_text(encoding="utf-8"))
    assert cursor["version"] == version
    assert cursor["mcpServers"]["pdfluent"] == plugin["mcpServers"]["pdfluent"]
    assert cursor["skills"] == plugin["skills"]
    assert f"## {version}" in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")


# The hosted plugins with both a Claude folder under plugins/ and a Cursor folder under cursor/.
# cursor/pdfluent-hosted has no Claude counterpart since the Claude plugin was dropped.
HOSTED_PLUGINS = ("pdfluent-extract", "pdfluent-pdf")


def test_hosted_cursor_plugins_live_outside_the_claude_plugin_folders():
    # The Claude plugin directory refuses a plugin folder that also holds another tool's manifest,
    # so each Cursor manifest has its own folder under cursor/, with copies of the skills and icon.
    marketplace = json.loads((ROOT / ".cursor-plugin/marketplace.json").read_text(encoding="utf-8"))
    sources = {p["name"]: p["source"] for p in marketplace["plugins"]}
    for name in HOSTED_PLUGINS:
        claude_dir = ROOT / "plugins" / name
        cursor_dir = ROOT / "cursor" / name
        assert not (claude_dir / ".cursor-plugin").exists()
        assert sources[name] == f"./cursor/{name}"
        cursor = json.loads((cursor_dir / ".cursor-plugin/plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((claude_dir / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        assert cursor["version"] == claude["version"]
        assert (cursor_dir / cursor["logo"]).read_bytes() == (claude_dir / ".claude-plugin/icon.png").read_bytes()
        claude_skills = sorted(p.relative_to(claude_dir / "skills") for p in (claude_dir / "skills").rglob("*") if p.is_file())
        cursor_skills = sorted(p.relative_to(cursor_dir / "skills") for p in (cursor_dir / "skills").rglob("*") if p.is_file())
        assert claude_skills == cursor_skills
        for rel in claude_skills:
            assert (cursor_dir / "skills" / rel).read_bytes() == (claude_dir / "skills" / rel).read_bytes()


def test_plugin_icon_is_a_square_png_in_range():
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    icon = ROOT / plugin["icon"]
    assert icon.is_file() and icon.stat().st_size < 2 * 1024 * 1024
    data = icon.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert width == height and 512 <= width <= 2048


def test_launcher_lock_pins_this_version_with_hashes():
    lock = (ROOT / "uv.lock").read_text(encoding="utf-8")
    version = pdfluent_mcp.__version__
    assert re.search(rf'^name = "pdfluent-mcp"\nversion = "{re.escape(version)}"$', lock, re.M)
    assert 'hash = "sha256:' in lock


def test_privacy_policy_url_in_manifest_and_readme():
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    assert plugin["privacyPolicyUrl"] == "https://pdfluent.com/privacy/"
    assert "](https://pdfluent.com/privacy/)" in (ROOT / "README.md").read_text(encoding="utf-8")
