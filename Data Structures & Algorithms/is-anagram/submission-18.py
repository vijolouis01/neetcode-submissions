class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = dict()
        for ch in s:
            s_count[ch] = s_count.get(ch, 0) + 1
        for ch in t:
            if ch not in s_count:  
                return False
            s_count[ch] -= 1
            if s_count[ch] == 0:
                del s_count[ch]
        return not s_count              
        