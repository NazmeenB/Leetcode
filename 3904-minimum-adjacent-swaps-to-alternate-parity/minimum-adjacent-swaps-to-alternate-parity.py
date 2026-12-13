class Solution:
    def minSwaps(self, nums: list[int]) -> int:

        even_pos = []
        odd_pos = []

        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                even_pos.append(i)
            else:
                odd_pos.append(i)

        even_count = len(even_pos)
        odd_count = len(odd_pos)

        if abs(even_count - odd_count) > 1:
            return -1

        def calculate(pos):
            swaps = 0

            for i in range(len(pos)):
                swaps += abs(pos[i] - 2 * i)

            return swaps

        if even_count > odd_count:
            return calculate(even_pos)

        elif odd_count > even_count:
            return calculate(odd_pos)

        else:
            return min(calculate(even_pos), calculate(odd_pos))