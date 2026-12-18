class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        L, R = float("inf"), float("-inf")
        for _, start, end in trips:
            L = min(L, start)
            R = max(R, end)
        
        N = R - L + 1
        pass_change = [0] * (N + 1)
        for passengers, start, end in trips:
            pass_change[start - L] += passengers
            pass_change[end - L] -= passengers
        
        cur_pass = 0
        for change in pass_change:
            cur_pass += change
            if cur_pass > capacity:
                return False
        return True
