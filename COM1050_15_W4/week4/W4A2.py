a=float(input())
while a!=int(a):
    a=float(input())
a=int(a)
if a <=0:
    print(a,"nho hon 0")
elif a ==1:
    print(a,"khong phai la so nguyen to ")
if a==2:
            print(a,"la so nguyen to")
else:
    for i in range (2,int(a**0.5+2)):
        if a%i==0 :
            print(a,"khong phai la so nguyen to")
            i = -1
            break
    if i != -1:
        print(a,"la so nguyen to")