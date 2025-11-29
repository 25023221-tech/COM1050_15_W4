
def lengCollatz(a):
    t=1
    while a !=1:
      if a%2==0:
        a=a/2
      else:
        a=3*a +1
      t+=1
    return t
so= int(input('nhập số nguyên dương n:'))
t=1
b=[]
d=[]
for i in range (1,so +1):
  b.append(lengCollatz(i)) 
  d.append(i)
for i in d:
  if lengCollatz(i)==max(b):
   print(i,max(b))
   break