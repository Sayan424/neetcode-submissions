from collections import Counter
class Solution:
    def hammingWeight(self, n: int) -> int:
        ans = Counter(bin(n)[2:])
        return ans['1'] # ans[1] is not working because ans = Counter(k) stores strings