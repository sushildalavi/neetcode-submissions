class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Anagrams must have the same number of letters.
        if len(s) != len(t):
            return False

        # Each dictionary maps a letter to the number of times it appears.
        counts_s = {}
        counts_t = {}

        for char in s:
            # Start at 0 for a new letter, then count this occurrence.
            counts_s[char] = counts_s.get(char, 0) + 1

        for char in t:
            counts_t[char] = counts_t.get(char, 0) + 1

        # Same letters and same counts means the strings are anagrams.
        return counts_s == counts_t