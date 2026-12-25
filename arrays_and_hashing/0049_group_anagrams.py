# https://leetcode.com/problems/group-anagrams/

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = defaultdict(list)

        base = ord('a')

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - base] += 1

            anagrams[tuple(count)].append(s)

        return list(anagrams.values())
