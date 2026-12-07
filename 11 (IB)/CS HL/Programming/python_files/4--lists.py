l = [12, 9, 16, 10, 4, 8, 15, 9, 13, 18, 12, 15.4]

print("".join([str(l[i]) if i % 2 == 0 else " " for i in range(len(l))]))