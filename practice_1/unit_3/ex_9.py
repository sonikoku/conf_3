def count_bits(n: int) -> int:
    count = 0
    
    if n < 0:
        n = n & 0xFFFFFFFF
        
    while n > 0:
        count += n & 1
        n >>= 1
        
    return count

value = int(input("Введите число: "))
print(f"Количество единичных битов: {count_bits(value)}")