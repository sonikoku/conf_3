def to_int8(n: int) -> int:
    bits = n & 0xFF
    if bits >= 128:
        return bits - 256
    return bits

value = int(input("Введите число: "))
print(f"Результат: {to_int8(value)}")