class Solution:
    def reverseBits(self, n: int) -> int:
        res=0
        for i in range(32):
           digit=n%2
           res=res*2+digit
           n=n//2
        return res

        