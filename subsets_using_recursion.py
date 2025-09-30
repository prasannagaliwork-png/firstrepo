def generate(ind,curr_subset,ans,arr):
    if(ind==len(arr)):
        ans.append(curr_subset.copy())
        return
    curr_subset.append(arr[ind])
    generate(ind+1,curr_subset,ans,arr)
    curr_subset.pop()
    generate(ind+1,curr_subset,ans,arr)
def subsets(arr):
    curr_subset=[]
    ans=[]
    ind=0
    generate(ind,curr_subset,ans,arr)
    return ans
arr=[1,2,3]
print(subsets(arr))