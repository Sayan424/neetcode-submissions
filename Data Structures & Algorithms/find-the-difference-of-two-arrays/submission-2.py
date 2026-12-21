class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        common = list(set(nums1) & set(nums2))
        x , y = list(set(nums1)), list(set(nums2))
        for i in list(x):
            for j in common:
                if j == i:
                    x.remove(j)
        for i in list(y):
            for j in common:
                if j == i:
                    y.remove(j)
        return [x,y]