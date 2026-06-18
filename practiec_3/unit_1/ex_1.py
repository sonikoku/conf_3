def sum_even_imperative(nums: list[int]) -> int:

    total_sum = 0
    
    for num in nums:
        if num % 2 == 0:
            total_sum += num
            
    return total_sum

# императивный стиль