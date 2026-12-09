class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_anagrams = defaultdict(list)
        for word in strs:
            sorted_word = ''.join(sorted(word))
            group_anagrams[sorted_word].append(word)
        # for word in strs:
        #     count = [0]*26
        #     for ch in word:
        #         count[ord(ch) - ord('a')] += 1
        #     group_anagrams[tuple(count)].append(word)
        return list(group_anagrams.values())     
        