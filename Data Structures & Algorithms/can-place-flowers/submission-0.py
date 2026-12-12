class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        f = [0] + flowerbed + [0] # to search both backward and forward

        for i in range(1, len(f) - 1):
            if f[i - 1] == 0 and f[i] == 0 and f[i + 1] == 0:
                f[i] = 1
                n -= 1
        return n<=0 # n<=0 [1,0,0,0,0,0,0,1]; n=1 n goes to negetive if n == 0 >>> false so n<=0 true