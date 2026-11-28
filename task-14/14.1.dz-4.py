num=4**36 + 3*4**20 + 4**15 + 2*4**7 + 49
d=[]
while num:
    d.append(num%16)
    num//=16
print(len(set(d)))
