class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1
        if x == 1 or x == -1 or x == 0:
            if x == 0 or x == 1:
                return x
            else:
                if n % 2 == 0:
                    return x*-1
                elif n % 2 == 1:
                    return x
        elif n >= 0:
            for i in range(n):
                res=res*x
            return res
        elif n < 0: 
            n = n * -1
            for i in range(n):
                res = res*x
            return(1/res)

