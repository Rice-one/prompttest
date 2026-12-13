import json

import pytest

from prompttest.assertions import run_assertions


@pytest.mark.parametrize(
    "actual, expected",
    [
        (True, 1), (1, True), (False, 0), (0, False),
        ({"active": True}, {"active": 1}),
        ([True, {"count": 0}], [1, {"count": False}]),
    ],
)
def test_json_has_distinguishes_booleans_from_numbers(actual, expected):
    result = run_assertions(json.dumps({"value": actual}), [{"json_has": {"value": expected}}])[0]
    assert not result.passed
    assert "'value': expected" in result.message


@pytest.mark.parametrize(
    "actual, expected",
    [(1, 1.0), (True, True), (None, None),
     ({"counts": [1, 2.0]}, {"counts": [1.0, 2]})],
)
def test_json_has_preserves_matching_json_values(actual, expected):
    result = run_assertions(json.dumps({"value": actual}), [{"json_has": {"value": expected}}])[0]
    assert result.passed, result.message
