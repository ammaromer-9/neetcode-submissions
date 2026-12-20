class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        freq = [[]for i in range(len(nums)+ 1)]

        for i in nums:
            counts[i] += 1
        for i, n in counts.items():
            freq[n].append(i)
        solution = []
        for i in range(len(freq) -1, 0, -1):
            for n in freq[i]:
                solution.append(n)
                if len(solution) == k:
                    return solution       
        
        