class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_product = []
        for i in range(len(nums)):
            curr_product = 1
            for j in range(len(nums)):
                if i == j:
                    continue
                curr_product = curr_product * nums[j]
            total_product.append(curr_product)
        return total_product