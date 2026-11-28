from re import finditer
with open(r'../files/24_1975.txt')as f:
    data=f.readline()
pattern=r'[^P]*(P[^P]+)+P[^P]*'
matches=[i.group() for i in finditer(pattern,data)]
print(len(max(matches,key=len)))