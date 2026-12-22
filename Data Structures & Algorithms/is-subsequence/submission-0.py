class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        l=[]
        if not s:
            return True
        else:
            for i in s:
                if i in t:
                    l.append(True)
                else:
                    l.append(False)
        return True if all(l)==True else False