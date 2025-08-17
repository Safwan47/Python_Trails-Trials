N=int(input())
a=[2,4,7,11,13,17,19,23,27,25]
cost=0
last=0
'''#making list

for i in range(0,N):
    x=int(input())
    a.append(x)
print(a)'''
#if multiple of 1st element found then (1) cost = 1st element value (2) the multiple gets updated to +1 of the same value
#if no multiple found normal traversal = number of jumps 


for i in range(0,N):
    if a[i]%a[0]==0 and a[i]!=a[0]:
            cost=a[0]
            a[i]=a[i]+1
            last=i

for j in range(last+1,N):
      if a[j]%a[last]==0:
            cost=cost+a[last]
            a[last]=a[last]+1
            last=j 

if last==(N-1):
     print(cost,"if")
else:
     cost=cost+len(a)-1-last
     print(cost,"else")