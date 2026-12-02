from collections import Counter
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        count_t = Counter(t)
        count_s = Counter(s)

        for i in count_t:
            if i not in count_s or count_s[i] < count_t[i]:
                return i