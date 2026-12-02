def search(nums: list[int], target: int) -> int:
    lo = 0  # nums[x] < target
    hi = len(nums) - 1  # nums[x] >= target

    if nums[lo] == target:
        return lo

    while hi - lo > 1:
        m = lo + (hi - lo) // 2
        if nums[m] >= target:
            hi = m
        else:
            lo = m

    return hi if hi < len(nums) and nums[hi] == target else -1


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        return search(nums, target)
