def binary_to_decimal(binary_str: str) -> int:
    result = 0
    power = 0

    for digit in reversed(binary_str):
        if digit == '1':
            result += 2 ** power
        power += 1

    return result