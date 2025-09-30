def moveZeroes(nums):
    ind=0
    for i in range(len(nums)):
        if nums[i]!=0:
            nums[ind]=nums[i]
            ind+=1
    for i in range(ind,len(nums)):
        nums[i]=0
    print(nums)
nums=list(map(int,input().split(",")))
moveZeroes(nums)