class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr = [1] * len(nums)

        k = 1
        for i in range(len(nums)):
            arr[i] = k
            k *= nums[i]

        k = 1
        for i in range(len(nums)-1, -1, -1):
            arr[i] *= k
            k *= nums[i]

        return arr


        