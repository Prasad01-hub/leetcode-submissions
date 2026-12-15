class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def findbound(isFirst):
            l,r=0,len(nums)-1
            b=-1
            while l<=r:
                mid=l+(r-l)//2
                if nums[mid]==target:
                    b=mid
                    if isFirst:
                        r=mid-1
                    else:
                        l=mid+1
                elif nums[mid]<target:
                    l=mid+1
                else:
                    r=mid-1
            return b
        s=findbound(isFirst=True)
        e=findbound(isFirst=False)
        return [s,e]

       
