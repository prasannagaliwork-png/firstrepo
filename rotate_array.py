def rotate(nums,k):
    n=len(nums)
    k=k%n
    def rev(left,right):
        while left<right:
            nums[left],nums[right]=nums[right],nums[left]
            left+=1
            right-=1
    rev(0,n-1)
    rev(0,k-1)
    rev(k,n-1)
    print(nums)
nums=[1,2,3,4,5,6,7]
rotate(nums,3)