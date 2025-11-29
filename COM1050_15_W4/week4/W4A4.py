a =int(input())
t=0
if a==0:
    t=1
else:
   while a >0:
       a=int(a/10)
       t+=1
print('so chu so cua a la',t)
