class Solution:
    def hammingWeight(self, n: int) -> int:
        if n<=2**32 and n>=0:
            res=bin(n)[2:].count("1")
        return res
        