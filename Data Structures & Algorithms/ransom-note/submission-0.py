from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        s = [Counter(ransomNote), Counter(magazine)]

        for i in s[0]:
            if s[1][i] < s[0][i]:
                return False
        return True