class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set=set(nums)
        long=0
        for num in nums_set:
          if num-1 not in nums_set:
            count=1
            current=num
            while current+1 in nums_set:
                count+=1
                current+=1
            long=max(long,count)
        return long


        