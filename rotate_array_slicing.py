def rotate(nums,k):
    n=len(nums)
    k=k%n
    nums[:]=nums[-k:]+nums[:-k]
    print(nums)
nums=[1,2,3,4,5,6]
rotate(nums,3)