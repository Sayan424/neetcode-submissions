class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []
        for i in range(0,n+1):
            output.append(format(i, '032b').count('1'))
        return output