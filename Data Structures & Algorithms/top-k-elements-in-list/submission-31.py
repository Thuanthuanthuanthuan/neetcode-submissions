class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        buckets = [[] for i in range(len(nums) + 1)]
        count = {}

        #get count
        for num in nums:
            count[num] = count.get(num,0) + 1

        #fill buckets
        for num, cnt in count.items():
            buckets[cnt].append(num)

        
        ans = []
        #reverse n retrieve from buckets
        for i in range(len(buckets) -1 , -1, -1):
            for val in buckets[i]:
                ans.append(val)
                if len(ans) == k:
                    return ans
                