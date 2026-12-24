def min_eating_speed(piles, h):
    low, high = 1, max(piles)
    while low <= high:
        speed = (low + high) // 2
        hours = sum((pile + speed - 1) // speed for pile in piles)
        if hours <= h:
            high = speed - 1
        else:
            low = speed + 1
    return low


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        return min_eating_speed(piles, h)