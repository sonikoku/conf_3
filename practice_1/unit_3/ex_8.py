def enable_flag(flags: int, bit: int) -> int:
    return flags | (1 << bit)


def disable_flag(flags: int, bit: int) -> int:
    return flags & ~(1 << bit)


def is_flag_enabled(flags: int, bit: int) -> bool:
    return (flags & (1 << bit)) != 0