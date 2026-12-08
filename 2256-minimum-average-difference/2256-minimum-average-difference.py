class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        presum=[]
        cursum=0
        n=len(nums)
        for i in range(len(nums)):
            cursum+=nums[i]
            presum.append(cursum)
        print(presum)
        avg=[]
        for i in range(len(nums)):
            if (n-i-1)!=0:
                dif=abs(presum[i]//(i+1)-(presum[-1]-presum[i])//(n-i-1))
                avg.append(dif)
            else:
                avg.append(presum[i] // (i + 1))
        print(avg)
        minin=-1
        curmin=float("inf")
        for i in range(len(avg)):
            if avg[i]<curmin:
                minin=i
                curmin=avg[i]
        return minin
