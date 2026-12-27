from collections import Counter
class Solution:
    def hammingWeight(self, n: int) -> int:
        k = bin(n)[2:]
        ans = Counter(k)
        return ans['1'] # ans[1] is not working because ans = Counter(k) stores strings