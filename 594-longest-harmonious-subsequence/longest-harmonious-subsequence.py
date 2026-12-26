class Solution:
    def findLHS(self, nums: list[int]) -> int:
        mpp = {}

        for num in nums:
            mpp[num] = mpp.get(num,0)+ 1
        longest = 0
        for num in mpp:
            if num+1 in mpp:
                length = mpp[num]+mpp[num+1]
                longest = max(longest,length)
        return longest