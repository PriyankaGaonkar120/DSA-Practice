n=7
count=0
for i in range(n,0,-1):
    if n%i==0:
        count+=1

if count==2:
    print("It is prime")
else:
    print("It is not Prime")
