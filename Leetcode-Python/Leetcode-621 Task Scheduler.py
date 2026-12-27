from collections import Counter
import heapq

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        # 统计每种任务的出现次数
        count = Counter(tasks)

        # Python 默认是最小堆，通过负数实现最大堆
        # 每个元素代表一种任务，只需要记录剩余次数
        heap = [-num for num in count.values()]
        heapq.heapify(heap)

        res = 0

        while heap:
            # 暂存本轮执行后仍未完成的任务
            temp = []
            # 记录本轮实际执行的任务数量
            executed = 0

            # 每轮最多执行 n+1 个不同的任务
            while executed < n + 1 and heap:
                # 贪心：优先执行剩余次数最多的任务
                # 避免后期因高频任务过于集中而产生大量 idle
                num = heapq.heappop(heap)

                # 由于存储的是负数，+1 相当于剩余次数减1
                num += 1

                # 如果任务尚未完成，暂存到 temp
                # 不立即放回堆，防止同一种任务在本轮重复执行
                if num != 0:
                    temp.append(num)

                executed += 1

            # 本轮结束，将未完成的任务重新放回堆中
            for num in temp:
                heapq.heappush(heap, num)

            # 如果还有任务，需要补齐冷却时间，耗时 n+1
            # 如果是最后一轮，无需等待，只计算实际执行时间
            res += n + 1 if heap else executed

        return res


#核心思想是优先执行剩余次数多的任务 每一轮(n+1) 每个至多执行一次 用max-heap实现