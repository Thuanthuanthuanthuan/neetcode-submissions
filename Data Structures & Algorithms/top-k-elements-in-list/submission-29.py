class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        buckets = [[] for i in range(len(nums) + 1)]
        count = {}

        #get count 
        for i in range(len(nums)):
            count[nums[i]] = count.get(nums[i], 0) + 1

        # use freq as key to add to buckets
        for num, cnt in count.items():
            buckets[cnt].append(num)

        res = []
        #retrieve from buckets
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                
                if len(res) == k:
                    return res
        