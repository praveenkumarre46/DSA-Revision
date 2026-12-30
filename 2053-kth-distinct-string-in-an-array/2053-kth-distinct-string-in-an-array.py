class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for ele in arr:
            if ele in freq:
                freq[ele]+=1
            else:
                freq[ele]=1
        for ele in arr:
            if freq[ele]==1:
                k-=1
            if k==0:
                return ele
        return ""

        