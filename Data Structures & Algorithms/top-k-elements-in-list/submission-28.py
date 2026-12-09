class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        buckets = [[] for i in range(len(nums) + 1)]
        count = {}

        #get count
        for i in range(len(nums)):
            count[nums[i]] = count.get(nums[i], 0) + 1

        #append num using freq as key
        for n, cnt in count.items():
            buckets[cnt].append(n)

        res = []
        #get num from buckets
        for i in range(len(buckets) - 1, 0, -1):
            for n in buckets[i]:
                res.append(n)
                if len(res) == k:
                    return res