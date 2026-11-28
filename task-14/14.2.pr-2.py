from string import printable as alph
maxl=0
ans=0
for x in range(10, 14):
    for y in range(9, x):
        sx = alph[x]
        sy = alph[y]
        num1 = int(f'7{sx}37{sy}', 14)
        num2 = int(f'9{sy}63', x)
        num3 = int(f'15148', y)
        num = num1 + num2 - num3
        if num > maxl:
            maxl=num
            ans=num//(x+y)
print(ans)