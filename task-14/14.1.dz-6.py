for x in range(0,100):
    num= 3 * 7**(x + 1) + 13 * 7**(x + 2) + 31 * 7**(3 * x) + 1 * 7**(2 * x)
    d=[]
    while num:
        d.append(num%7)
        num//=7
    if sum(d)==18:
        print(x)
        break
