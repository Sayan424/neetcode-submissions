class Solution:
    def clearDigits(self, s: str) -> str:
        chars = list(s)
        w = 0
        for i in range(len(chars)):
            if chars[i].isdigit():
                w-=1
            else:
                chars[w] = chars[i]
                w += 1
        return "".join(chars[:w])