from __future__ import annotations

import re


PAN_ENTITY_TYPES = set("ABCFGHLJPT")


def normalize_digits(value: str) -> str:
    return re.sub(r"\D", "", value)


def verhoeff(value: str) -> bool:
    digits = normalize_digits(value)
    if len(digits) != 12 or digits[0] in {"0", "1"}:
        return False

    multiplication = [
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        [1, 2, 3, 4, 0, 6, 7, 8, 9, 5],
        [2, 3, 4, 0, 1, 7, 8, 9, 5, 6],
        [3, 4, 0, 1, 2, 8, 9, 5, 6, 7],
        [4, 0, 1, 2, 3, 9, 5, 6, 7, 8],
        [5, 9, 8, 7, 6, 0, 4, 3, 2, 1],
        [6, 5, 9, 8, 7, 1, 0, 4, 3, 2],
        [7, 6, 5, 9, 8, 2, 1, 0, 4, 3],
        [8, 7, 6, 5, 9, 3, 2, 1, 0, 4],
        [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
    ]
    permutation = [
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        [1, 5, 7, 6, 2, 8, 3, 0, 9, 4],
        [5, 8, 0, 3, 7, 9, 6, 1, 4, 2],
        [8, 9, 1, 6, 0, 4, 3, 5, 2, 7],
        [9, 4, 5, 3, 1, 2, 6, 8, 7, 0],
        [4, 2, 8, 6, 5, 7, 3, 9, 0, 1],
        [2, 7, 9, 3, 8, 0, 6, 4, 1, 5],
        [7, 0, 4, 6, 9, 1, 3, 2, 5, 8],
    ]

    checksum = 0
    for index, char in enumerate(reversed(digits)):
        checksum = multiplication[checksum][permutation[index % 8][int(char)]]
    return checksum == 0


def luhn(value: str) -> bool:
    digits = normalize_digits(value)
    if not 13 <= len(digits) <= 19 or len(set(digits)) == 1:
        return False

    total = 0
    should_double = False
    for char in reversed(digits):
        number = int(char)
        if should_double:
            number *= 2
            if number > 9:
                number -= 9
        total += number
        should_double = not should_double
    return total % 10 == 0


def pan_entity_check(value: str) -> bool:
    candidate = value.strip().upper()
    if not re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", candidate):
        return False
    return candidate[3] in PAN_ENTITY_TYPES


VALIDATORS = {
    "verhoeff": verhoeff,
    "luhn": luhn,
    "pan_entity_check": pan_entity_check,
}
