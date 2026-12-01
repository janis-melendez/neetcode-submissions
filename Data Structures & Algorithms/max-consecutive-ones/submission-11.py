class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_c, c = 0, 0

        for num in nums:
            c = c + 1 if num else 0
            max_c = max(max_c, c)

        return max_c