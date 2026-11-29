class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        minheap =[]

        for num in nums:
            if len(minheap) < k:
                heapq.heappush(minheap,num)
            else:
                heapq.heappushpop(minheap ,num)

        return minheap[0]
        
