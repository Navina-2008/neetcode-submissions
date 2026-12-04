class Solution:
    def isPalindrome(self, s: str) -> bool:
        a=s.lower()
        r=""
        for i in a:
            if i.isalnum():
                r=r+i
        for i in range(len(r)):
            if r[i]!=r[len(r)-i-1]:
                return False
        return True
            

        