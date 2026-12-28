class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = {}

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord('a')] += 1
            
            if tuple(count) not in anagram:
                anagram[tuple(count)] = []

            anagram[tuple(count)].append(s)

        return list(anagram.values())