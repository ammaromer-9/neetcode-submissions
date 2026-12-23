class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        freq = [[] for i in range(len(nums)+ 1)]

        for i in nums:
            counts[i] += 1
        for i in counts:
           freq[counts[i]].append(i)
        result = []
        for i in range(len(freq) -1, 0, -1):
            for i in freq[i]:
                result.append(i)
            if len(result) == k:
                return result
        
        