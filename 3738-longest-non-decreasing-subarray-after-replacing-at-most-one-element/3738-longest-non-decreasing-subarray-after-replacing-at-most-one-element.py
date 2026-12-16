mx = lambda x, y: x if x > y else y

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:

        n, ans = len(nums), 0
        pref, suff = [1] * n, [1] * n

        for i in range(n - 1):
            if  nums[i+1] >= nums[i]: 
                pref[i+1] =  pref[i] + 1
 
            if  nums[~(i + 1)] <= nums[~i]: 
                suff[~(i + 1)] =  suff[~i] + 1

        for i in range(n):
            if 0 < i < n - 1:                   # 1. We replace a singleton in between
                if nums[i - 1] <= nums[i + 1]:  #    two increasing subarrays.
                    ans = mx(ans, pref[i - 1] + suff[i + 1])
                    continue

            if 0 < i:                           # 2. We replace the element to the
                ans = mx(ans, pref[i - 1])      #    right of increasing subarray.  
                                                
            if i < n - 1:                       # 3. We replace element to 
                ans = mx(ans, suff[i + 1])      #    left of decreasing subarray.
                                                
        return ans + 1