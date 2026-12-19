class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        # meetings[]: [[start, end), ...]
        meetings.sort()

        available_heap = [i for i in range(n)]
        used_heap = [] # (end_time, room_number)
        count = [0] * n

        for start, end in meetings:
            # finish meetings
            while used_heap and start >= used_heap[0][0]:
                _, room = heapq.heappop(used_heap)
                heapq.heappush(available_heap, room)
            
            if not available_heap:
                end_time, room = heapq.heappop(used_heap)
                end = end_time + (end - start)
                heapq.heappush(available_heap, room)
            
            room = heapq.heappop(available_heap)
            heapq.heappush(used_heap, (end, room))
            count[room] += 1
        
        return count.index(max(count))

