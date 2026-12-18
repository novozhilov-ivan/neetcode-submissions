class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        res, max_heap = "", []
        for num, char in [(-a, "a"), (-b, "b"), (-c, "c")]:
            if num:
                heapq.heappush(max_heap, (num, char))
        
        while max_heap:
            count, char = heapq.heappop(max_heap)
            if len(res) > 1 and res[-1] == res[-2] == char:
                if not max_heap:
                    break
                count2, char2 = heapq.heappop(max_heap)
                count2 += 1
                res += char2
                if count2:
                    heapq.heappush(max_heap, (count2, char2))
            else:
                count += 1
                res += char
            if count:
                heapq.heappush(max_heap, (count, char))

        return res
