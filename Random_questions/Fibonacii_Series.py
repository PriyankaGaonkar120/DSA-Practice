n=7
first=0
sec=1
res=[]
for i in range(n):
    res.append(first)
    first,sec=sec,first+sec
print(res)


