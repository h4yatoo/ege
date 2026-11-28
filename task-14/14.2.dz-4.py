def convertto10(num,sys):
    res=0
    num=num[::-1]
    for  i in range(len(num)):
        res+=num[i]*(sys**i)
    return res
ans=set()
for x in range(10,67):
    for y in range(0,x):
        num1=convertto10([7,3,x,1,y],67)
        num2=convertto10([4,9,y,6],x)
        ans.add(num1+num2)
print(len(ans))
