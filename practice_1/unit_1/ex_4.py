def mini_converter(num_str: str, base: int):

    decimal_num = int(num_str, base)
    print(f"В десятичной системе: {decimal_num}")
    
    if base != 2:
        print(f"Binary: {bin(decimal_num)[2:]}")
        
    if base != 8:
        print(f"Octal: {oct(decimal_num)[2:]}")
        
    if base != 16:
        print(f"Hex: {hex(decimal_num)[2:]}")

user_num = input("Введите число: ")
user_base = int(input("Введите основание исходной системы (2, 8 или 16): "))

print("\nВывод:")
mini_converter(user_num, user_base)