def permute(nums: list[int]) -> list[list[int]]:
    solutions = []

    stack = [[n] for n in nums]

    while stack:
        perm = stack.pop()
        if len(perm) == len(nums):
            solutions.append(perm)
        else:
            stack.extend(_next_valid_states(perm, nums))

    return solutions


def _next_valid_states(perm, nums):
    for n in nums:
        if n not in perm:
            yield perm + [n]


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        return permute(nums)
