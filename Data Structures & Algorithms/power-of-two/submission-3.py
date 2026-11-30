class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False
        while n % 2 ==0:
            n>>=1 #bit wise right shift
        return n == 1