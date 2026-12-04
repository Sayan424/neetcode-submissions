from collections import Counter
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        l=Counter([j for i in grid for j in i])
        val = []


        for key, values in l.items():
            if values == 2:
                val.append(key)
        for i in range(1,len(l)+2):
            if i not in l:
                val.append(i)
        return val