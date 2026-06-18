def to_binary(n: int) -> str:

    if n == 0:
        return "0"

    negative = False
    if n < 0:
        negative = True
        n = -n

    bits = []
    while n > 0:
        bits.append(str(n % 2))
        n //= 2

    bits.reverse()
    result = ''.join(bits)

    return '-' + result if negative else result