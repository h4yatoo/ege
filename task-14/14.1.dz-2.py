num=51*7**12 - 7**3 - 22
n=0
while num:
    n+=num%7
    num//=7
print(n)
