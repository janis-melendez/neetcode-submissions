# Approaches (one pass):
# - set `n` to size of nums and create new_array of size 2n
# - walk through nums:
#   - set `new_array[i]` and `new_array[i + n]` to `nums[i]`
# - return `new_array`  

# Key Takeaways:
# - new_array is 2n size
# - values can be saved as nums[i] and nums[i + n]
# - above means we can do all 2n values in n passes 

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        new_array = [None] * (2 * n)

        for i, num in enumerate(nums):
            new_array[i] = nums[i]
            new_array[i+n] = nums[i]

        return new_array