class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        found_map = dict()

        for index, number in enumerate(nums):
            difference = target - number
            
            if difference not in found_map.keys():
                found_map[number] = index
            else:
                return [found_map[difference], index]
            