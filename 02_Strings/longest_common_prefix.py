"""
Problem: Longest Common Prefix
Leetcode: 14
Topic: Strings
Approach: Vertical Scanning

Time Complexity: O(n * m)
Space Complexity: O(1) auxiliary Space
"""

from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        if not strs:
            return ""

        for i in range(len(strs[0])):

            char = strs[0][i]

            for word in strs[1:]:

                if i >= len(word) or word[i] != char:
                    return strs[0][:i]

        return strs[0]


# Test cases
if __name__ == "__main__":

    solution = Solution()

    test_cases = [
        ["flower", "flow", "flight"],
        ["dog", "rececar", "car"],
        ["ab", "a"],
        ["abc", "abc", "abc"],
        [""],
        []
    ]

    for strs in test_cases:

        result = solution.longestCommonPrefix(strs)

        print(f"Input: {strs}")
        print(f"Output: {result}")
        print("-" * 30)