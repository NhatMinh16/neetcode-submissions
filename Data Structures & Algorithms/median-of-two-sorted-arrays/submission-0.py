class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        l, r = 0, len(nums1)
        half = (len(nums1) + len(nums2) + 1) // 2
        while l <= r:
            i = (l + r) // 2
            j = half - i
            left_nums1 = nums1[i-1] if i > 0 else float("-inf")
            right_nums1 = nums1[i] if i < len(nums1) else float("inf")
            left_nums2 = nums2[j - 1] if j > 0 else float("-inf")
            right_nums2 = nums2[j] if j < len(nums2) else float("inf")
            if left_nums1 <= right_nums2 and left_nums2 <= right_nums1:
                if (len(nums1) + len(nums2)) % 2 != 0:
                    median = max(left_nums1, left_nums2)
                else:
                    median = (max(left_nums1, left_nums2) + min(right_nums1, right_nums2)) / 2
                return median
            elif left_nums2 > right_nums1:
                l = i + 1
            else:
                r = i - 1


