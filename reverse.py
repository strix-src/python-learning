a = int(input())
ge = a % 10
shi = a % 100 // 10
bai = a // 100
print(f"{ge * 100 + shi * 10 + bai}")
