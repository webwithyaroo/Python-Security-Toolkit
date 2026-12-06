import hashlib
from types import SimpleNamespace

import pytest
from typer.testing import CliRunner

from pykit.hashing import hash_file
from pykit.main import app

runner = CliRunner()


def mock_expected_hash_prompt(monkeypatch, expected: str) -> None:
    monkeypatch.setattr(
        "pykit.main.questionary.text",
        lambda *_args, **_kwargs: SimpleNamespace(ask=lambda: expected),
    )


def test_hash_file_returns_sha256_digest(tmp_path) -> None:
    file = tmp_path / "note.txt"
    file.write_bytes(b"hello world")

    expected = hashlib.sha256(b"hello world").hexdigest()
    result = hash_file(file)

    assert result == expected


def test_hash_file_supports_selected_algorithm(tmp_path) -> None:
    file = tmp_path / "note.txt"
    file.write_bytes(b"hello world")

    assert (
        hash_file(file, algorithm="sha256")
        == hashlib.sha256(b"hello world").hexdigest()
    )
    assert (
        hash_file(file, algorithm="blake2b")
        == hashlib.blake2b(b"hello world").hexdigest()
    )
    assert hash_file(file, algorithm="md5") == hashlib.md5(b"hello world").hexdigest()


def test_hash_file_handles_empty_file(tmp_path) -> None:
    file = tmp_path / "empty.txt"

    with pytest.raises(FileNotFoundError):
        hash_file(file)


def test_hash_file_raises_for_missing_file(tmp_path) -> None:
    file = tmp_path / "missing.txt"

    try:
        hash_file(file)
    except FileNotFoundError as error:
        assert str(file) in str(error)
    else:
        raise AssertionError("Expected FileNotFoundError")


def test_hash_file_invalid_algorithm(tmp_path):
    file = tmp_path / "note.txt"
    file.write_bytes(b"hello world")

    with pytest.raises(ValueError):
        hash_file(file, algorithm="fake_algo")


def test_hash_command_verifies_matching_digest(tmp_path, monkeypatch) -> None:
    file = tmp_path / "note.txt"
    file.write_bytes(b"hello")
    expected = hashlib.sha256(b"hello").hexdigest()
    mock_expected_hash_prompt(monkeypatch, expected)

    result = runner.invoke(app, ["hash", str(file), "--check"])

    assert result.exit_code == 0
    assert "Match!" in result.stdout


def test_hash_command_fails_for_mismatched_digest(tmp_path, monkeypatch) -> None:
    file = tmp_path / "note.txt"
    file.write_bytes(b"hello")
    mock_expected_hash_prompt(monkeypatch, "incorrect")

    result = runner.invoke(app, ["hash", str(file), "--check"])

    assert result.exit_code == 1
    assert "Mismatch!" in result.output
