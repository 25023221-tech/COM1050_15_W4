a=int(input("số đầu tiên "))
b=int(input("số tiếp theo "))
t=0
for i in range (1,a):
    if a%i==0:
        t+=i
if t==b:
    print(a,"và",b,"là cặp số thân thiết")
else:
    print(a,"và",b,"không là cặp số thân thiết")