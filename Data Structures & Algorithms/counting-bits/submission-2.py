class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [bin(i).count('1') for i in range(0,n+1)]
        
        return output