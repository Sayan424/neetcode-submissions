class Solution:
    def clearDigits(self, s: str) -> str:
        res = []
        for i in range(len(s)):
            if s[i] >= '0' and s[i] <= '9':
                res.pop()
            else:
                res.append(s[i])
        return "".join(res)