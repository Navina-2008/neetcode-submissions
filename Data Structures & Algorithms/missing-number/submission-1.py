class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n=len(nums)
        total=0
        actual_sum=0
        for i in range(n+1):
            total=total+i
        for i in range(len(nums)):
            actual_sum=actual_sum+nums[i]
        return total-actual_sum
