class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def fit(cand):
            count = (cand // a) + (cand // b) + (cand // c) \
                    - (cand // ab) - (cand // ac) - (cand // bc) \
                    + (cand // abc)
            return count >= n

        ab = a * b // math.gcd(a, b)
        ac = a * c // math.gcd(a, c)
        bc = b * c // math.gcd(b, c)
        abc = a * bc // math.gcd(a,bc)
        left, right = 1, n * min(a, b, c)
        while left < right:
            mid = left + (right - left) // 2
            if fit(mid):
                right = mid
            else:
                left = mid + 1

        return left
        