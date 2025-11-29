a= int(input("nhap a:", ))
d=[]
b=int(input("nhap b:",))
for c in range (a,b+1):
    if c <=0:
        print(a,"nho hon 0")
    elif c ==1:
        a=a
    if c==2 or c==3:
        d.append(c)
    elif (c-1)%6==0 :
        d.append(c)  
    elif (c+1)%6==0:
        d.append(c)
print(sum(d))