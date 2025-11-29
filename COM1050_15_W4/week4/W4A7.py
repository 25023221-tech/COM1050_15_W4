a= int(input("nhập số vào đây:"))
b=[]
d=[]
for i in range (1,int(a**0.5+2)):
    if a%i==0:
        b.append(i)
        for c in b:
            if c <=0:
                print(a,"nho hon 0")
            if c ==1:
                a=a
            if c==2 or c==3:
                d.append(c)
            elif (c-1)%6==0 :
                d.append(c)  
            elif (c+1)%6==0:
                d.append(c)            
print("ước nguyên tố lớn nhất của ",a, "là",max(d))
