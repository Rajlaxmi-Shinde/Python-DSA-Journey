from typing import List

class Solution:

    def groupAnagram(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for word in strs:

            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        result = list(groups.values())

        return result

# Testing
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

obj = Solution()
print(obj.groupAnagram(strs))