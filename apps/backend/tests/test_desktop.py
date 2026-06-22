from __future__ import annotations

from pathlib import Path

import pytest

from aura_x.modules.desktop.service import DesktopService, PathOutsideHomeError


def test_create_and_list(tmp_path: Path) -> None:
    svc = DesktopService(home=tmp_path)
    result = svc.create_folder("Projects")
    assert result.status.value == "ok"
    assert (tmp_path / "Projects").is_dir()

    listing = svc.list_dir("")
    assert "Projects/" in listing.detail["entries"]  # type: ignore[index]


def test_path_escape_blocked(tmp_path: Path) -> None:
    svc = DesktopService(home=tmp_path)
    with pytest.raises(PathOutsideHomeError):
        svc.create_folder("../escape")
