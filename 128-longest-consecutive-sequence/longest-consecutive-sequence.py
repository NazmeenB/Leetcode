class Solution:
    def longestConsecutive(self, nums):
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if num - 1 not in numSet:
                cnt = 1
                x = num

                while x + 1 in numSet:
                    x += 1
                    cnt += 1

                longest = max(longest, cnt)

        return longest