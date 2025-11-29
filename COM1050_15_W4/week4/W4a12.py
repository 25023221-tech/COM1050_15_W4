n=int(input("số tiền gửi vào:"))
a=int(input("số tháng gửi:"))
for i in range (1,a+1):
    n=n*(1+0.007)
print("số tiền cả gốc và lãi là:",int(n))