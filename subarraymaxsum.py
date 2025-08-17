K=int(input())
a = list(map(int, input().split()))
max=[]
i=0


while (i+K-1)!=len(a):
    chk=sum(a[i:i+K])
    max.append(chk)
    i+=1

max.sort(reverse=True)

print(int(max[0]))
























'''
# User inputs: 10 20 30 40 50

# The original line
map_object = map(int, input().split()) 

# To view and use the numbers, convert it to a list
my_list = list(map_object) 
print(my_list) # Output: [10, 20, 30, 40, 50]

# Or iterate through it directly with a for loop
# Note: You can only iterate through a map object once!
for number in map_object:
    print(number)
N=int(input())
K=int(input())
'''