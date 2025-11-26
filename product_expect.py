a=[1,2,3,4]
b=[]
for index,num in enumerate(a):
    ans=1
    for i in range(index+1,len(a),1):
        ans*=a[i]
    for j in range(index-1,-1,-1):
        ans*=a[j]
    b.append(ans)
print(b)    