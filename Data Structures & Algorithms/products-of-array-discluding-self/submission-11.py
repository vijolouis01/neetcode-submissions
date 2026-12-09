class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        post = 1
        product = [1]*len(nums)
        for index in range(len(nums)):
            product[index] = post
            post *= nums[index]
        pre = 1
        for index in range(len(nums)-1, -1, -1):
            product[index] *= pre 
            pre *= nums[index]  
        return product    
        