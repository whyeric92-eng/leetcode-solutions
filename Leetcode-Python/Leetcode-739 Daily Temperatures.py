class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        t = temperatures
        stack = [(t[0], 0)]
        n = len(t)
        answer = [0] * n
        for i in range(1, n):
            while stack and t[i] > stack[-1][0]:
                temp = stack.pop(-1)
                answer[temp[1]] = i - temp[1]
            stack.append((t[i], i))
        return answer
#用单调栈解决 
#典型特色: 对于数组中的每一个元素，寻找某个方向上第一个比它大或小的元素。