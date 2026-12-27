class Solution:
    def hammingWeight(self, n: int) -> int:
        return bin(n)[2:].zfill(32).count('1')