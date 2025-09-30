def majorityElement(nums):
    nums.sort()
    k=nums[len(nums)//2]
    print(k)
nums=[1,2,1,2,2,2]
majorityElement(nums)