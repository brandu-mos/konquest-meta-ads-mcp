"""Tests for persistent vault storage helpers."""

from meta_ads_mcp.engine import storage


def test_resolve_slug_reloads_registry_without_process_restart(tmp_path, monkeypatch):
    """A registry update must be visible to an already-running process."""
    project_root = tmp_path / "project"
    registry_path = project_root / "config" / "accounts.yaml"
    registry_path.parent.mkdir(parents=True)
    fake_module_path = project_root / "meta_ads_mcp" / "engine" / "storage.py"

    monkeypatch.setattr(storage, "__file__", str(fake_module_path))
    monkeypatch.setattr(storage, "_slug_cache", {})

    registry_path.write_text(
        "clients:\n  first-client:\n    account_id: act_first\n",
        encoding="utf-8",
    )
    assert storage.resolve_slug("act_first") == "first-client"

    registry_path.write_text(
        "clients:\n  second-client:\n    account_id: act_second\n",
        encoding="utf-8",
    )
    assert storage.resolve_slug("act_second") == "second-client"
    assert storage.resolve_slug("act_first") is None
