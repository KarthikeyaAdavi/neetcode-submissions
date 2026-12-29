class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        result=[]
        for num in numset:
            if num-1 not in numset:
                curr=[num]
                while True:
                    if num+1 in numset:
                        num=num+1
                        curr.append(num)
                    else:
                        if len(result)<len(curr):
                            result=curr
                            break
                        else:    
                            curr=[]
                            break
        return len(result)