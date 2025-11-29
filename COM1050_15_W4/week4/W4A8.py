a = input("Nhập n: ")
b = int(a[::-1])
step = 0
while int(a)!=int(b):
    a= int(a)+int(b)
    b=(str(a)[::-1])
    step+=1
print(a)
print(step)