class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        buckets = [[] for i in range(len(nums) + 1)]
        tracker = {}

        # get count
        for i in range(len(nums)):
            tracker[nums[i]] = tracker.get(nums[i], 0) + 1

        # fill buckets
        for num, cnt in tracker.items():
            buckets[cnt].append(num)


        res = []
        #retrieve from buckets
        for i in range(len(buckets) - 1, -1, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res

        