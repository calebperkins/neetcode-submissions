M = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


def letter_combinations(digits):
    stack = []
    if digits:
        stack.append("")
    solutions = []

    while stack:
        p = stack.pop()

        if len(p) == len(digits):
            solutions.append(p)
        else:
            i = len(p)
            chars = M[digits[i]]
            stack.extend(p + char for char in chars)

    return solutions


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        return letter_combinations(digits)
