from collections import Counter
def frequencySort(nums):
    d=Counter(nums)
    u_d=sorted(d.items(),key=lambda x:(x[1],-x[0]))
    result=[]
    for i,j in u_d:
        for k in range(j):
            result.append(i)
    return result
frequencySort(nums)
nums=[1,2,2,2,2,1,2,2,1]
