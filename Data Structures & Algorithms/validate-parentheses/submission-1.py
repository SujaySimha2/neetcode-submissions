class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "}": "{", "]": "["}
        for i in s:
            if i in {"(", "{", "["}:
                stack.append(i)
            else:
                if len(stack) > 0 and stack[-1] == pairs.get(i):
                    stack.pop()
                else:
                    return False
        return not stack