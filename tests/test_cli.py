from __future__ import annotations

import pytest

from gh_profile import cli


def test_cli_version_exits_cleanly(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        cli.main(["--version"])
    assert exc_info.value.code == 0
    captured = capsys.readouterr()
    assert "gh-profile" in captured.out


def test_cli_rejects_invalid_username(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        cli.main(["bad/user name"])
    assert exc_info.value.code == 1
    captured = capsys.readouterr()
    assert "valid GitHub username" in captured.err


def test_cli_strips_at_prefix_and_runs_app(monkeypatch: pytest.MonkeyPatch) -> None:
    started: list[str] = []

    class DummyApp:
        def __init__(self, username: str) -> None:
            self.username = username

        def run(self) -> None:
            started.append(self.username)

    monkeypatch.setattr(cli, "GitHubProfileApp", DummyApp)
    cli.main(["@tahaenasraoui-debug"])
    assert started == ["tahaenasraoui-debug"]
