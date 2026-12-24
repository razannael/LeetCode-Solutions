class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:

        if not intervals:
            return 0

        intervals.sort()
        minHeap = []

        for start,end in intervals:

            if minHeap and minHeap[0] <= start:
                heapq.heappop(minHeap)

            heapq.heappush(minHeap,end)

        return len(minHeap)
        