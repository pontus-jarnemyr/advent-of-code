from __future__ import annotations
import typer
from enum import Enum
from pathlib import Path
from typing import Annotated

__all__ = [
    "Part",
    "verbose_option",
    "input_file_option",
    "part_option",
]


class Part(str, Enum):
    ONE = "one"
    TWO = "two"
    BOTH = "both"

    @property
    def active_parts(self) -> list[Part]:
        if self == Part.BOTH:
            return [Part.ONE, Part.TWO]
        return [self]


input_file_option = Annotated[
    Path,
    typer.Option(
        "-i",
        "--input-file",
        help="Path to input file",
        exists=True,
        readable=True,
        resolve_path=True,
    ),
]

verbose_option = Annotated[
    bool,
    typer.Option(
        "-v",
        "--verbose",
        help="Enable debug output",
    ),
]

part_option = Annotated[
    Part,
    typer.Option(
        "-p",
        "--part",
        help="Which part to run",
    ),
]
