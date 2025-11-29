a= int(input("tổng số gà và chó là:"))
b=int(input("tổng số chân là:"))
gà =[]
chó=[]
for i in range (1,a+1):
    if  (b-2*i)/4==int((b-2*i)/4) and (b-2*i)/4 > 0 :
        gà.append(i)
        chó.append((b-2*i)/4) 
for x,y in zip(gà,chó):
    if not gà:
        print("invalid")
    else:
        print("số gà và chó thỏa mãn là")
        print(x,',',int(y))