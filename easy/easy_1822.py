class Solution:
    def arraySign(self, nums: list[int]) -> int:
        f=1
        for i in  nums:
            f=f*i
        if f>0:
            return 1
        elif f<0:
            return -1
        else:
            return 0