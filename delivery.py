#  157814707
from typing import List


def min_platforms(weights: List[int], limit: int) -> int:

    weights.sort()
    left: int = 0
    right: int = len(weights) - 1
    platforms: int = 0

    while left <= right:
        if weights[left] + weights[right] <= limit:
            left += 1
            right -= 1
        else:
            right -= 1
        platforms += 1
    
    return platforms


def main() -> None:
    import sys
    data = sys.stdin.read().strip().split()
    if not data:
        return
    
    weights: List[int] = list(map(int, data[:-1]))
    limit: int = int(data[-1])

    result: int = min_platforms(weights, limit)
    print(result)


if __name__ == "__main__":
    main()
