def generate_parenthesis(n: int) -> list[str]:
    assert 1 <= n <= 7
    stack = [""]
    solutions = []

    while stack:
        pair = stack.pop()
        openers = pair.count("(")
        closers = pair.count(")")

        if len(pair) == 2 * n:
            solutions.append(pair)
            continue

        if openers < n:
            stack.append(f"{pair}(")
        if closers < openers:
            stack.append(f"{pair})")

    return solutions


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        return generate_parenthesis(n)
