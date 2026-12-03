class Solution:
    def reverseString(self, s: List[str]) -> None:
        l = []
        for i in s:
            l.append(i)
        i = 0
        while l: #till l is not empty
            s[i] = l.pop()
            i +=1
