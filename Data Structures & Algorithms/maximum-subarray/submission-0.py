class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sub_array = nums[0]
        curr = 0

        for num in nums:
            curr += num
            max_sub_array = max(curr, max_sub_array)
            
            if curr < 0:
                curr = 0
            
        return max_sub_array