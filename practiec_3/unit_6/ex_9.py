def fizzbuzz_logic(n: int) -> str:
    
    result = ""

    if n % 3 == 0:
        result += "Fizz"

    if n % 5 == 0:
        result += "Buzz"
    
    return result if result else str(n)
    
# логический стиль (ну... почти)
