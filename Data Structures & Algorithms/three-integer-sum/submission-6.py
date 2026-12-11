class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        n = len(nums)
        for index in range(n-2):
            left = index + 1
            right = n - 1
            if nums[index] > 0:
                break
            if index > 0 and nums[index] == nums[index-1]:
                continue   
            while left < right:
                total = nums[index] + nums[left] + nums[right]
                if total == 0:
                    result.append([nums[index],nums[left], nums[right]])
                    left += 1
                    right -= 1 
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                    while left < right and nums[right] == nums[right+1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return result                                
        