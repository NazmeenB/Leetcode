class Solution:
    def subarraySum(self, nums, k):
        prefixSum = 0
        cnt = 0
        mpp = {}

        mpp[0] = 1

        for i in range(len(nums)):
            prefixSum += nums[i]

            remove = prefixSum - k

            cnt += mpp.get(remove, 0)

            mpp[prefixSum] = mpp.get(prefixSum, 0) + 1

        return cnt