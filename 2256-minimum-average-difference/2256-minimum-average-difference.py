class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)

        prefix = []
        total = 0

        for num in nums:
            total += num
            prefix.append(total)

        min_diff = float('inf')
        result = 0

        for i in range(n):
            left_avg = prefix[i] // (i + 1)
        
            if i == n - 1:
                right_avg = 0
            else:
                right_avg = (total - prefix[i]) // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                result = i
        return result
