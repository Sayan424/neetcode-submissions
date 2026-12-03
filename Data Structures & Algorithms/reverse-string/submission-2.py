class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        t = []
        for i in range (len(s) - 1, -1, -1): # if len(s) = 5 start at 4 stop 0 steps -1
            t.append(s[i])
        for i in range(len(s)):
            s[i] = t[i] #changing the contents of s in-place
        