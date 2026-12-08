import pytest
from aoc.day_6 import solve_part_one


@pytest.mark.parametrize("given,expected", [
    ("7-8\n6-9,8\n1-4,6\n5-7,6,2\n,9-2,4\n3-1\n8-3\n", "6")
])
def test_part_one(given: str, expected: str):
    assert solve_part_one(given) == expected
