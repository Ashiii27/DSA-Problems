from itertools import chain
from math import inf
from typing import List

_REPLACEMENT_LEN = 1
# Bridging across a drop requires a non-decreasing subarray of length at least 2.
_MIN_BRIDGEABLE_LEN = 2


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        prev = -inf
        left_len = 0
        cur_start = 0
        max_subarr_len = 0

        # 1. Split into maximal non-decreasing subarrays and evaluate adjacent pairs.
        for idx, val in enumerate(chain(nums, (-inf,))):
            if val >= prev:
                prev = val
                continue

            right_len = idx - cur_start
            if left_len == 0:
                # 2. Entire array is already non-decreasing; no replacement is needed.
                if idx == n:
                    return n
                left_len = right_len
                cur_start = idx
                prev = val
                continue

            # 3. Find best length from two adjacent non-decreasing subarrays
            # with one edit.
            # 4. Test bridging by editing the left non-decreasing subarray's tail.
            is_left_tail_replaceable = (
                left_len >= _MIN_BRIDGEABLE_LEN
                and nums[cur_start - 2] <= nums[cur_start]
            )

            # 5. Test bridging by editing the right non-decreasing subarray's head.
            is_right_head_replaceable = (
                right_len >= _MIN_BRIDGEABLE_LEN
                and nums[cur_start - 1] <= nums[cur_start + 1]
            )

            if is_left_tail_replaceable or is_right_head_replaceable:
                # 6. Merge both non-decreasing subarrays if either edit fixes the drop.
                merged_len = left_len + right_len
            else:
                # 7. Unbridgeable drop: extend the longer non-decreasing subarray by one.
                longer = left_len if left_len > right_len else right_len
                merged_len = longer + _REPLACEMENT_LEN

            if merged_len > max_subarr_len:
                max_subarr_len = merged_len

            left_len = right_len
            cur_start = idx
            prev = val

        return max_subarr_len