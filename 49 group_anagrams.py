# leetcode 45: group anagrams

class Solution:
  def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
    res = {}

    for word in strs:
      key = "".join(sorted(word))

      if key not in res:
        res[key] = []

      res[key].append(word)

    return list(res.values) 