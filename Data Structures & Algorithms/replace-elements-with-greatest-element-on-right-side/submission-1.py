# Approach:
# A. reverse running max <- O(n) time, O(1) space <- Ideal if we care about space
# - set max to -1
# - Walk through arr backwards; Compare max to current index, set current index to be the max
# - return updated array
# B. Update new array <- O(n) time, O(n) space. <- Ideal if we don't want to mutate the original array.
# - create new array equal to length and set max to -1
# - walk through original array backwards; compare max to current index, set current index to be the max, update max
# - return new array
# Key takeaways: 
# - Max number will always be to the right
# - Should only include numbers to the right of the number, meaning max should be updated AFTER the the index value should

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        new_arr = [0] * n
        right_max = -1

        for i in range(n - 1 , -1, -1):
            old = arr[i]
            new_arr[i] = right_max
            right_max = max(old, right_max)

        return new_arr