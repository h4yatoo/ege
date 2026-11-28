def convertto10(num, sys):
    res = 0
    num = num[::-1]
    for i in range(len(num)):
        res += num[i] * (sys ** i)
    return res
for p in range(16, 100):
    num1 = convertto10([1, 7, 4, 9, 6], p)
    num2 = convertto10([9, 1, 15, 8, 3], p)
    num3 = convertto10([13, 9, 5, 4, 3], p)
    num=num1+num2+num3
    if num%12==0:
        print(num//12)