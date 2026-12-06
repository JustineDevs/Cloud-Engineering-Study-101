#!/usr/bin/env python3
"""Minimal terminal verifier for atomic curriculum challenges.

Usage: python verification/verify_challenge.py
Replace the import and cases for the day's challenge.
"""
from dataclasses import dataclass
from typing import Callable, Any


@dataclass
class Case:
    name: str
    value: Any
    expected: Any


def verify(fn: Callable[[Any], Any], cases: list[Case]) -> None:
    for case in cases:
        actual = fn(case.value)
        assert actual == case.expected, (
            f"{case.name}: expected {case.expected!r}, got {actual!r}"
        )
    print(f"PASS: {len(cases)} cases")


if __name__ == "__main__":
    # Replace this identity example with the day's function.
    verify(lambda value: value, [Case("empty", [], []), Case("value", [1], [1])])
