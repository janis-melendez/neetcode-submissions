# Approach:
# - instantiate max_consec = 0, curr_count 
# - walk through nums; if 1, increment_count. else update max_consec and reset curr_count
# - return max_consec

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_c, c = 0, 0

        for num in nums:
            if num == 1:
                c += 1
            else:
                max_c = max(max_c, c)
                c = 0

        max_c = max(max_c, c)

        return max_c
