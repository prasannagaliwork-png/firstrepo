def removeDuplicates(nums):
    uniq = sorted(list(set(nums)))
    for i in range(len(uniq)):
        nums[i] = uniq[i]
    return len(uniq)

nums = [0,0,1,1,2,2,3,3]
k = removeDuplicates(nums)
print("New length:", k)
print("Modified array:", nums[:k])
