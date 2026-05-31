class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        found_map = dict()

        for index, number in enumerate(nums):
            difference = target - number
            
            if difference in found_map.keys():
                return [found_map[difference], index]
            else:
                found_map[number] = index
            