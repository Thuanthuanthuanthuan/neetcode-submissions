class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        buckets = [[] for i in range(len(nums) + 1)]
        count = {}

        #count
        for num in nums:
            count[num] = count.get(num,0) + 1

        #append to buckets
        for num, cnt in count.items():
            buckets[cnt].append(num)

        ans = []
        #retrieve from buckets
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                ans.append(num)

                if len(ans) == k:
                    return ans


        
        