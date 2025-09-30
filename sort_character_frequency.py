from collections import Counter
def Solution(s):
    d=Counter(s)
    u_d=sorted(d.items(),key=lambda x:-x[1])
    result=""
    for i,j in u_d:
        result+=i*j
    print(result)
s="tree"
Solution(s)
