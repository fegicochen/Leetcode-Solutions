class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # l1 = 0
        # l2 = 0
        # merged = []
        # while l1 != m and l2 != n:
        #     e1 = nums1[l1]
        #     e2 = nums2[l2]
        #     if e1 <= e2:
        #         merged.append(e1)
        #         l1 += 1
        #     else:
        #         merged.append(e2)
        #         l2 += 1
        # if l1 == m and l2 == n:
        #     nums1[:] = merged
        #     return
        # if l1 == m:
        #     while l2 != n:
        #         merged.append(nums2[l2])
        #         l2 += 1
        #     nums1[:] = merged
        #     return
        # else:
        #     while l1 != m:
        #         merged.append(nums1[l1])
        #         l1 += 1
        #     nums1[:] = merged
        #     return

        i = m + n - 1
        l1 = m - 1
        l2 = n - 1

        while l1 >= 0 and l2 >= 0:
            if nums1[l1] > nums2[l2]:
                nums1[i] = nums1[l1]
                l1 -= 1
            else:
                nums1[i] = nums2[l2]
                l2 -= 1
            i -= 1
        while l2 >= 0:
            nums1[i] = nums2[l2]
            l2 -= 1
            i -= 1
        # Time: O(n + m), Space: O(1)



        