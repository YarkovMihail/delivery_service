#  157814707
from typing import List


def min_platforms(weights: List[int], limit: int) -> int:

    #  Сортируем веса для использования двух указателей
    weights.sort()
    left: int = 0
    right: int = len(weights) - 1
    platforms: int = 0

    while left <= right:
        #  Если самый лёгкий и самый тяжёлый помещаются вместе
        if weights[left] + weights[right] <= limit:
            left += 1
            right -= 1
        else:
            #  Иначе берём только тяжёлого
            right -= 1
        platforms += 1
    
    return platforms


def main() -> None:
    #  Чтение входных данных
    import sys
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    #  Первая строка — веса роботов
    weights: List[int] = list(map(int, data[:-1]))
    #  Последнее число — лимит
    limit: int = int(data[-1])

    result: int = min_platforms(weights, limit)
    print(result)


if __name__ == "__main__":
    main()
