class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0

        exp = n
        if exp < 0:
            x = 1.0 / x
            exp = -exp

        res = 1.0
        while exp > 0:
            if exp & 1:
                res *= x
            x *= x
            exp >>= 1

        return res