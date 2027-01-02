from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = defaultdict(int)
        for char in s1:
            count[char] += 1
        
        def compare(p2):
            count_copy = defaultdict(int)
            for char in p2:
                count_copy[char] += 1
            return count == count_copy

        l1 = len(s1)
        l2 = len(s2)
        for i in range(l2-l1+1):
            if compare(s2[i:i+l1]):
                return True
        return False
#本质还是brute force，但是用hash_table优化了搜索比较，可以AC，但仍有待提高

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)
        if m > n:
            return False

        target = defaultdict(int)
        window = defaultdict(int)

        for char in s1:
            target[char] += 1

        for i in range(m):
            window[s2[i]] += 1

        if target == window:
            return True

        for i in range(m, n):
            left = s2[i-m]
            window[left] -= 1

            if window[left] == 0:
                del window[left]
            #删除值为0的键，保持dict干净

            window[s2[i]] += 1

            if target == window:
                return True

        return False
#sliding window优化