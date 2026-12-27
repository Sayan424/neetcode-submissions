class Solution:
    def hammingWeight(self, n: int) -> int:
        return format(n, '032b').count('1')