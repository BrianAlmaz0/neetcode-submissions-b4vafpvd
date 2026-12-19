class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for _ in range(len(nums) + 1)]

        count = Counter(nums)
        for key, val in count.items():
            buckets[val].append(key)
        
        res = []
        for i in range(len(buckets) - 1, - 1, - 1):
            for val in buckets[i]:
                if len(res) < k:
                    res.append(val)
        
        return res