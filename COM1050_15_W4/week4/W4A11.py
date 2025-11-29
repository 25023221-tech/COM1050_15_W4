n=int(input())
t=0
if n<1000000:

    for i in range (1,n+1):
        if n%i==0:
            if i%2==0:
                t+=1

                print("số ước nguyên dương của",n,"là:",t)
else:
    print("số này lớn hơn 1000000 ")

