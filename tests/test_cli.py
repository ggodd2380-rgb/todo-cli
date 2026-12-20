import pytest
import subprocess
import sys

from cli import main


def test_add_command(tmp_path, capsys):
    main(["--file", str(tmp_path / "tasks.json"), "add", "alpha"])
    assert "Added #1: alpha" in capsys.readouterr().out


def test_list_command_all_filter(tmp_path, capsys):
    path = str(tmp_path / "tasks.json")
    main(["--file", path, "add", "alpha"])
    capsys.readouterr()
    main(["--file", path, "list", "--filter", "all"])
    assert "alpha" in capsys.readouterr().out


def test_list_command_open_filter(tmp_path, capsys):
    path = str(tmp_path / "tasks.json")
    main(["--file", path, "add", "alpha"])
    capsys.readouterr()
    main(["--file", path, "list", "--filter", "open"])
    assert "alpha" in capsys.readouterr().out


def test_list_command_done_filter(tmp_path, capsys):
    path = str(tmp_path / "tasks.json")
    main(["--file", path, "add", "alpha"])
    capsys.readouterr()
    main(["--file", path, "done", "1"])
    capsys.readouterr()
    main(["--file", path, "list", "--filter", "done"])
    assert "alpha" in capsys.readouterr().out


def test_done_command(tmp_path, capsys):
    path = str(tmp_path / "tasks.json")
    main(["--file", path, "add", "alpha"])
    capsys.readouterr()
    main(["--file", path, "done", "1"])
    assert "Completed #1" in capsys.readouterr().out


def test_remove_command(tmp_path, capsys):
    path = str(tmp_path / "tasks.json")
    main(["--file", path, "add", "alpha"])
    capsys.readouterr()
    main(["--file", path, "remove", "1"])
    assert "Removed #1" in capsys.readouterr().out


def test_unknown_id_exits_cleanly(tmp_path, capsys):
    status = main(["--file", str(tmp_path / "tasks.json"), "done", "7"])
    captured = capsys.readouterr()
    assert status == 1
    assert "Unknown task id: 7" in captured.err
    assert "Traceback" not in captured.err


def test_cli_subprocess_success_exits_zero(tmp_path):
    result = subprocess.run(
        [sys.executable, "cli.py", "--file", str(tmp_path / "tasks.json"), "add", "alpha"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0
    assert "Added #1: alpha" in result.stdout
    assert result.stderr == ""


def test_cli_subprocess_unknown_id_exits_one(tmp_path):
    result = subprocess.run(
        [sys.executable, "cli.py", "--file", str(tmp_path / "tasks.json"), "done", "99"],
        capture_output=True, text=True,
    )
    assert result.returncode == 1
    assert result.stdout == ""
    assert "Unknown task id: 99" in result.stderr
    assert "Traceback" not in result.stderr
