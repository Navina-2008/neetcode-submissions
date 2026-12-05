class Solution:
    def isValid(self, s: str) -> bool:
        res = []

        for i in s:
            if i == "(" or i == "[" or i == "{":
                res.append(i)

            elif i == ")":
                if not res or res.pop() != "(":
                    return False

            elif i == "]":
                if not res or res.pop() != "[":
                    return False

            elif i == "}":
                if not res or res.pop() != "{":
                    return False

        return len(res) == 0