class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        t_sum = {}

        for i, n in enumerate(nums):
            diff = target - n

            if diff in t_sum:
                return [t_sum[diff], i]
            t_sum[n] = i
        
        return

