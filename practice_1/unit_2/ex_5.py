def to_uint8(n: int) -> int:
    return n & 0xFF

value = int(input("Введите число: "))
print(f"Результат: {to_uint8(value)}")