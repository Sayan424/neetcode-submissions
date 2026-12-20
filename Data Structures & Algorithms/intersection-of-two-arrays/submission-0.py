class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        ans = []
        nums3 = [set(nums1),set(nums2)]
        smaller, larger = (set(nums1), set(nums2)) if set(nums1)<set(nums2) else (set(nums2), set(nums1))
        for i in larger:
            if i in smaller:
                ans.append(i)
        return ans