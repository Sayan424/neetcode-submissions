from collections import Counter
class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        ctn = Counter(arr1)
        ans = []
        seen = set(arr2)

        for i in arr2:
            ans.extend([i] * ctn[i])

        for i in sorted(ctn.keys()):
            if i not in seen:
                ans.extend([i] * ctn[i])

        return ans