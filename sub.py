#!/usr/bin/env python3
"""Simple utilities for complex-number subtraction with flexible parsing."""
from typing import Union, Tuple

ComplexLike = Union[complex, str, Tuple[float, float], list]


def parse_complex(x: ComplexLike) -> complex:
    if isinstance(x, complex):
        return x
    if isinstance(x, (tuple, list)) and len(x) >= 2:
        return complex(float(x[0]), float(x[1]))
    if isinstance(x, str):
        s = x.strip().replace('i', 'j')
        try:
            return complex(s)
        except ValueError:
            if ',' in s:
                a, b = s.split(',', 1)
                return complex(float(a), float(b))
            raise
    raise TypeError(f"Unsupported complex-like type: {type(x)!r}")


def sub_complex(a: ComplexLike, b: ComplexLike) -> complex:
    """Subtract two complex-like values and return a Python `complex`.

    Accepted input forms:
    - Python `complex` objects
    - strings like '1+2j' or '1+2i' or '3,4'
    - tuples/lists of two numbers (real, imag)
    """
    return parse_complex(a) - parse_complex(b)


if __name__ == "__main__":
    examples = [
        ((3, 4), (1, 2)),
        ("3+4j", "1+2j"),
        ("3+4i", "1-1i"),
        (3 + 4j, 1 + 2j),
        ("-1.5+2.25j", "0.5-0.25j"),
        ("3,4", "-1,2"),
    ]
    for a, b in examples:
        res = sub_complex(a, b)
        print(f"{a} - {b} = {res!r}")

    assert sub_complex((3, 4), (1, 2)) == 2 + 2j
    assert sub_complex("3+4j", "1+2j") == 2 + 2j
    print("All assertions passed.")
