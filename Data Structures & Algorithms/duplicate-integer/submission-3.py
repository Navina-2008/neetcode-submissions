class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        fin=set()
        for num in nums:
            if num in fin:
                return True
            fin.add(num)
        return False