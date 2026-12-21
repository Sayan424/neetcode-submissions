class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        ans = [[],[]]

        s1 = set(nums1)
        s2 = set(nums2)

        for i in s1:
            if i not in s2:
                ans[0].append(i) #appends unique values to ans[0] list
        
        for i in s2:
            if i not in s1:
                ans[1].append(i) #appends unique values to ans[1] list
        
        return ans