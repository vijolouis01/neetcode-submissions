class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pair = {'}':'{', ']':'[', ')': '('}
        for ch in s:
            if ch in pair:
                if len(stack) > 0 and pair[ch] == stack.pop():
                    continue
                else:
                    return False
            else:
                stack.append(ch)
        return len(stack) == 0                    
        