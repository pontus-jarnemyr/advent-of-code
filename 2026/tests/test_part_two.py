import pytest
from aoc.day_2 import figure_it_out


@pytest.mark.parametrize("asdf,expected_wpts,expected_distance", [
    ("rybryb", "rrbbyy", 32),
    ("vrvbvg", "rvvvbg", 33)
])
def test_part_two(asdf: str, expected_wpts: str, expected_distance):
    assert figure_it_out(asdf) == (expected_wpts, expected_distance)


@pytest.mark.parametrize("asdf,expected", [
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103)
])
def test_part_two_score_only(asdf: str, expected: int):
    assert figure_it_out(asdf)[1] == expected
