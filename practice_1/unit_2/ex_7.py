def to_uint8(n: int) -> int:
    return n & 0xFF


def to_int8(n: int) -> int:
    bits = n & 0xFF
    if bits >= 128:
        return bits - 256
    return bits


def compare_signed_unsigned(value):
    
    unsigned_res = to_uint8(value)
    signed_res = to_int8(value)

    print(f"Беззнаковое: {unsigned_res}")
    print(f"Знаковое: {signed_res}")

value = int(input("Введите исходное значение: "), 2) #0b11111111
compare_signed_unsigned(value)