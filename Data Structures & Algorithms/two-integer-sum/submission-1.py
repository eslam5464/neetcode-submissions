class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for index, value in enumerate(nums):
            output_needed= target - value
            nums_copy = nums[:]
            nums_copy.pop(index)

            if output_needed in nums_copy:
                return [index, nums_copy.index(output_needed)+1]
        