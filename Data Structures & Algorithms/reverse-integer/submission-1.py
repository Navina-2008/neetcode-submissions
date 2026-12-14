class Solution:
    def reverse(self, x: int) -> int:
        if x < -(2**31) or x > (2**31)-1:
            return 0

        a = abs(x)
        res = 0

        while(a > 0):
            digit = a % 10
            res = res * 10 + digit
            a = a // 10

        if x > 0:
            return res if res <= 2**31-1 else 0
        else:
            return -res if res <= 2**31 else 0