"""Test SciCookie UI helpers."""

from __future__ import annotations

from typing import Optional
from unittest.mock import patch

import pytest

from scicookie.ui import make_questions


def test_make_questions_without_help(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Ensure questions without help text do not raise a KeyError."""
    questions = {
        "project_name": {
            "message": "Type the project's title",
            "type": "text",
            "default": "Default Project",
            "visible": True,
        }
    }

    with patch(
        "scicookie.ui.inquirer.prompt",
        return_value={"project_name": "Custom Project"},
    ):
        answers = make_questions(questions)

    captured = capsys.readouterr()
    assert answers == {"project_name": "Custom Project"}
    assert ">> HELP:" not in captured.out


@pytest.mark.parametrize("help_value", [None, ""])
def test_make_questions_with_empty_or_none_help(
    capsys: pytest.CaptureFixture[str], help_value: Optional[str]
) -> None:
    """Ensure None or empty help text is omitted without crashing."""
    questions = {
        "project_name": {
            "message": "Type the project's title",
            "help": help_value,
            "type": "text",
            "default": "Default Project",
            "visible": True,
        }
    }

    with patch(
        "scicookie.ui.inquirer.prompt",
        return_value={"project_name": "Custom Project"},
    ):
        answers = make_questions(questions)

    captured = capsys.readouterr()
    assert answers == {"project_name": "Custom Project"}
    assert ">> HELP:" not in captured.out


def test_make_questions_with_help(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Ensure questions with help text still print the help message."""
    help_text = "Enter a short title for your project."
    questions = {
        "project_name": {
            "message": "Type the project's title",
            "help": help_text,
            "type": "text",
            "default": "Default Project",
            "visible": True,
        }
    }

    with patch(
        "scicookie.ui.inquirer.prompt",
        return_value={"project_name": "Custom Project"},
    ):
        answers = make_questions(questions)

    captured = capsys.readouterr()
    assert answers == {"project_name": "Custom Project"}
    assert f">> HELP: {help_text}" in captured.out
