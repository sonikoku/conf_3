number = int(input("Ввод: "))

def ex_1_convert(num: int) -> str:

    print("Вывод:")
    print(f"Binary: {bin(num)[2:]}")
    print(f"Octal: {oct(num)[2:]}")
    print(f"Hex: {hex(num)[2:]}")

ex_1_convert(number)