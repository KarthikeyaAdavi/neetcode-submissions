class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter={}

        for i in range(0,len(nums)):
            if nums[i] in counter:
                counter[nums[i]]+=1
            else:
                counter[nums[i]]=1

        freq_elems=[[] for x in range(0,max(counter.values())+1)]

        for num,v in counter.items():
            freq_elems[v].append(num)
            
        res=[]

        for arr in range(len(freq_elems)-1,0,-1):
            for num in freq_elems[arr]:
                res.append(num)
                if len(res)==k:
                    return res

