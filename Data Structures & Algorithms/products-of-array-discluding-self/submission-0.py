class Solution:
    def product(self,values:list):
        products = 1

        if len(values) == 1:
            return values[0]

        if set(values) == {0}:
            return 0

        for val in values:
            products = val * products

        return products

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output= []

        for num in nums:
            nums_temp = nums[:]
            nums_temp.remove(num)
            current_product = self.product(nums_temp)
            
            output.append(current_product)

        return output

        