def enable_flag(flags: int, bit: int) -> int: 
    return flags | (1 << bit)

def disable_flag(flags: int, bit: int) -> int: 
    return flags & ~(1 << bit)

def is_flag_enabled(flags: int, bit: int) -> bool: 
    return (flags & (1 << bit)) != 0


def main():
    status = int(input("Введите статус: "))

    bit_to_change = int(input("Какой бит изменить (0, 1, 2, 3)? "))
    action = input("Включить (+) или выключить (-)? ")

    if action == "+":
        status = enable_flag(status, bit_to_change)
    elif action == "-":
        status = disable_flag(status, bit_to_change)

    print(f"Статус в десятичной: {status}")
    print(f"Статус в двоичной: {bin(status)[2:]}")

    active = []
    if is_flag_enabled(status, 0): active.append("онлайн")
    if is_flag_enabled(status, 1): active.append("заблокирован")
    if is_flag_enabled(status, 2): active.append("администратор")
    if is_flag_enabled(status, 3): active.append("подтверждён email")

    print(f"Активные флаги: {', '.join(active)}")

main()