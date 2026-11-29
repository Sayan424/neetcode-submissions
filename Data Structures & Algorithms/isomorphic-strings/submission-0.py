class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def pattern(word: str) -> list[int]:
            seen = {}
            res = []
            for i in word:
                if i not in seen:
                    seen[i]=len(seen) # used to insert 0 indexwise repeted 
                res.append(seen[i]) #stores the value of seen[i] in res
            return res
        return pattern(s)==pattern(t)