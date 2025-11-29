a=int(input("nhập vào số nguyên dương:"))
b=[]
d=[]
for i in range (1,a+1):
    if i**0.5==int(i**0.5):
        for c in str(i):
            d.append(c)
        if len(d)==len(set(d)):
            b.append(i)
        d.clear()
if not b:
    print("no number")
else:
    print("các số chính phương nhỏ hơn",a,"là",b)

