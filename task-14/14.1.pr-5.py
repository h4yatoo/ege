cnt = 0
for x in range(1, 10000):
    if (5**3 <= x < 5**4) and (3**4 <= x < 3**5) and (x % 16 == 13):
        cnt += 1
print(cnt)