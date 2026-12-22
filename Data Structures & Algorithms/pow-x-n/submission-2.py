class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1
        if x == 1:
            return 1
        elif n >= 0:
            for i in range(n):
                res=res*x
            return res
        elif n < 0: 
            n = n * -1
            for i in range(n):
                res = res*x
            return(1/res)

