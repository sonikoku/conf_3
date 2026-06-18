def sum_filter_trans_imper(transactions: list[int]) -> int:
    total_sum = 0
    count = 0
    
    for trans in transactions:
        if trans > 0:
            total_sum += trans
            count += 1
            if count == 5:
                break
                
    return total_sum

# императивный стиль

def sum_filter_trans_func(transactions: list[int]) -> int:
    return sum([trans for trans in transactions if trans > 0][:5])

# декларативно-функциональном стиль

# короче решение в декларативно-функциональном стиле

# думаю читать легко и тот и тот, но лично мне легче декларативно-функциональном стиль

# думаю легче расширять в декларативно-функциональном стиле.
# добавить еще одно включение, и быстрее, и меньше места.