class Solution:
   def maxProduct(self, nums: List[int]) -> int:
    # take the largest two absolute values in `nums`
    a, b = nlargest(2, map(abs, nums))
    return a * b * 10**5