class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_cnt=0
        prod=1
        for num in nums:
            if num!=0:
                prod*=num
            if num==0:
                zero_cnt+=1
                
        if zero_cnt>1:
            return [0]*len(nums)
        
        result=[0 for num in nums]

        if zero_cnt==1:
            for i,n in enumerate(nums):
                if n == 0:
                    result[i]=prod
                else:
                    result[i]=0
            return result
                    

        for i,n in enumerate(nums):
            result[i]=prod//n
        return result

   

