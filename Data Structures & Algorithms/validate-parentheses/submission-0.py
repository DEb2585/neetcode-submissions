class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for c in s:
            if c in pairs:                      # closing bracket
                if not stack or stack[-1] != pairs[c]:
                    return False                # empty, or wrong opener on top
                stack.pop()                     # matched, remove the opener
            else:                               # opening bracket
                stack.append(c)

        return not stack                        # leftovers mean not closed