class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        set1, set2 = set(nums1), set(nums2)
        smaller, larger = (set1, set2) if len(set1)<len(set2) else (set2, set1)
        return [x for x in smaller if x in larger]