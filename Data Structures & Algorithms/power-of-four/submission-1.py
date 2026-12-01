from math import log
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        """if n<=0:
            return False
        i = 0
        while 4 ** i <= n:
            if 4 ** i == n:
                return True
            i+=1
        return False"""

        return n > 0 and log(n,4) % 1 == 0