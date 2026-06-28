import json
import sys
import types
from typing import Any, cast

import pytest

ollama_stub = types.ModuleType("ollama")
cast(Any, ollama_stub).chat = lambda **_: {}
sys.modules.setdefault("ollama", ollama_stub)


def test_clean_output_extracts_json_from_markdown() -> None:
    from llm import clean_output

    assert clean_output('```json\n{"name": "Ada"}\n```') == '{"name": "Ada"}'


def test_clean_json_extracts_first_object() -> None:
    from resume_parser import clean_json

    assert json.loads(clean_json('prefix {"profile": {"name": "Ada"}} suffix')) == {
        "profile": {"name": "Ada"}
    }


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, []),
        (["python"], ["python"]),
        ("python", ["python"]),
        (42, []),
    ],
)
def test_ensure_list_normalizes_common_values(value: object, expected: list[object]) -> None:
    from resume_parser import ensure_list

    assert ensure_list(value) == expected


def test_ensure_dict_rejects_non_dict_values() -> None:
    from resume_parser import ensure_dict

    assert ensure_dict(["not", "a", "dict"]) == {}


def test_fallback_shapes_match_between_parsers() -> None:
    from llm import fallback_data
    from resume_parser import get_fallback

    assert fallback_data().keys() == get_fallback().keys()
