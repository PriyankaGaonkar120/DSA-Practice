def inter(a,b):
    res=[]
    i=j=0
    while i<len(a) and j<len(b):
        if a[i]<b[j]:
            i+=1
        if a[i]>b[j]:
            j+=1
        else:
            if len(res)==0 or a[i]!=res[-1]:
                res.append(a[i])
            i+=1
            j+=1
    return res





a = [1, 2, 2, 3, 4]
b = [2, 2, 4, 6]
print(inter(a,b))
