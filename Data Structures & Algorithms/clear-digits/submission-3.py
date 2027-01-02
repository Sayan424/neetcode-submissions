class Solution:
    def clearDigits(self, s: str) -> str:
        chars = list(s)
        i = 0
        while i < len(chars):
            if chars[i].isdigit():
                chars.pop(i)
                chars.pop(i-1)
                i -= 1
            else:
                i+=1
        return "".join(chars)