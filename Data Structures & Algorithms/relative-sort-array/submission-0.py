class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        indx = {val: i for i, val in enumerate(arr2)}
        """for i in arr2:
            indx[i]=arr2.index(i)"""
        return sorted(arr1, key=lambda x: (indx.get(x, 1000 + x)))
