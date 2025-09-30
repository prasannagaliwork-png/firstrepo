def majorityElement(nums):
    c=0
    val=0
    for num in nums:
        if c==0:
            val=num
        if num==val:
            c+=1
        else:
            c-=1
    print(val)
nums=[1,2,2,1,1,2,2,2]
majorityElement(nums)