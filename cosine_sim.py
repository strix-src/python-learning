a=list(map(float,input('请输入列表1（用空格隔开）：').split()))
b=list(map(float,input('请输入列表2（用空格隔开）：').split()))
if len(a)!=len(b):
    raise ValueError('请输入长度相同的列表:')
print(a,b)
a_1=0
b_1=0
s=0
for i in a:
    a_1+=i**2
for i in b:
    b_1+=i**2
for x,y in zip(a,b):
    s+=x*y
print(f"cosine={s/((a_1**0.5)*(b_1**0.5))}")
