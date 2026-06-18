def input_scores() -> list[int]:
    return [45, 80, 60, 92, 55, 74]

def filter_passed(scores: list[int]) -> list[int]:
    passed = []

    for score in scores:
        if score >= 60:
            passed.append(score)

    return passed


def average(scores: list[int]) -> float:
    if len(scores) == 0:
        return 0.0
    
    total_sum = 0

    for score in scores:
        total_sum += score

    return total_sum / len(scores)

def main():
        all_scores = input_scores()
        passed_scores = filter_passed(all_scores)
        average_score = average(passed_scores)

        print(f"Средний балл: {average_score:.2f}")
              
if __name__ == "__main__":
    main()
# ^
# |
# я наконец-то смогла понять, кто такие переменные с двумя нижними подчеркиваниями благодаря ИИ хе-хе
# так что честно использую! теперь знаю, что это системные переменные и что в __name__ должно 
# лежать или __main__ или имя файла. И __main__ будет если запускать напрямую, а имя - при import
# Я ОПЯТЬ ОТВЛЕКЛАСЬ АААА... нет нет..долги по конфигурации...успеть

# процедурный стиль