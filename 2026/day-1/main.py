import collections
from argparse import ArgumentParser
from pathlib import Path


def _solve_part_one(input_file: Path) -> int:
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().splitlines()
    counter = collections.Counter(content)
    most_common = dict(counter.most_common(3))
    res = 1
    for item in most_common.keys():
        res *= int(item)
    return res


def _solve_part_two(input_file: Path) -> int:
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().splitlines()
    counter = collections.Counter(content)
    most_common = dict(counter.most_common())
    res = 1
    for i, item in enumerate(reversed(most_common.items()), start=1):
        res *= int(item[0])
        if i >= 3:
            break
    return res


def main():
    parser = ArgumentParser("AoC - Day 1")
    parser.add_argument("-i", "--input-file", type=Path, help="Path to input file", required=True)
    args = parser.parse_args()
    part_one_ans = _solve_part_one(args.input_file)
    print(part_one_ans)
    part_two_ans = _solve_part_two(args.input_file)
    print(part_two_ans)


if __name__ == "__main__":
    main()
