class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        
        min_diff = float('inf')
        result_index = 0
        
        for i in range(n):
            prefix_sum += nums[i]
            
            # Average of the first i + 1 elements
            left_avg = prefix_sum // (i + 1)
            
            # Average of the remaining n - i - 1 elements
            right_count = n - i - 1
            right_avg = (total_sum - prefix_sum) // right_count if right_count > 0 else 0
            
            diff = abs(left_avg - right_avg)
            
            # Strictly less than (<) ensures we keep the smallest index on ties
            if diff < min_diff:
                min_diff = diff
                result_index = i
                
        return result_index