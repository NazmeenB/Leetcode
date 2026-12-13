class Solution:
    def transformArray(self, nums: list[int]) -> list[int]:

        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[i] = 0
            else:
                nums[i] = 1
        
        i = 0
        j = len(nums) - 1

        while i < j:

            if nums[i] == 0:
                i += 1

            elif nums[j] == 1:
                j -= 1

            else:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1

        return nums
