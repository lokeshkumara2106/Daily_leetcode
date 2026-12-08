class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        mini = float('inf')
        ind = -1
        for i in range(n):
            prefix_sum += nums[i]
            left_avg = prefix_sum // (i + 1)
            right_count = n - i - 1
            right_avg = (total_sum - prefix_sum) // right_count if right_count > 0 else 0
            val = abs(left_avg - right_avg)
            if val < mini:
                mini = val
                ind = i
                
        return ind