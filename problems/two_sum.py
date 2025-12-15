"""Two Sum problem - return indices of two numbers that add up to target."""
from typing import List, Optional, Tuple


def two_sum(nums: List[int], target: int) -> Optional[Tuple[int, int]]:
    seen = {}
    for i, v in enumerate(nums):
        need = target - v
        if need in seen:
            return (seen[need], i)
        seen[v] = i
    return None


def run():
    nums = [2, 7, 11, 15]
    target = 9
    print('nums =', nums)
    print('target =', target)
    print('result =', two_sum(nums, target))


if __name__ == '__main__':
    run()
