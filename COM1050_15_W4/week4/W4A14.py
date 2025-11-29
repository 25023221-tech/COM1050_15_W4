a=int(input("số đầu tiên là: "))
b=int(input("số tiếp theo là:"))
c=[]
if a>=b:
     for i in range (1,a+1):
          if a%i==0 and b%i==0:
               c.append(i)
else:
     for i in range (1,b+1):
          if a%i==0 and b%i==0:
               c.append(i)

print("ước chung lớn nhất của",a,"và",b,"là", max(c))


          