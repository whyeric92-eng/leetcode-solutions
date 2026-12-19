from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:        
        count = defaultdict(int)
        left = 0
        count[s[left]] = 1
        res = 1
        for right in range(1, len(s)):
            count[s[right]] += 1
            while right - left + 1 > k + max(count.values()):
                count[s[left]] -= 1
                left += 1
            res = max(res, right - left + 1)
        return res
#这个题关键要想清楚什么样的substring是合法的 right - left + 1 > k + max(count.values())
#然后用什么数据结构来储存该sliding window里面每个字母的个数 hashtable