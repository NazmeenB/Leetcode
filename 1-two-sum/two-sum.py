class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Dictionary to store (element, index) pairs
        mpp = {}
        
        # Length of the nums list
        n = len(nums)
        
        for i in range(n):
            # Current number in the list
            num = nums[i]
            
            # Number needed to reach the target
            more_needed = target - num
 
            # Check if complement exists in dictionary
            if more_needed in mpp:
                """ Return the indices of the two
                numbers that sum up to target"""
                return [mpp[more_needed], i]
 
            """Store current number and 
            its index in dictionary"""
            mpp[num] = i
        
        # If no such pair found, return [-1, -1]
        return [-1, -1]