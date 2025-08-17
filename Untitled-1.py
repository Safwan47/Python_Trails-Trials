'''s=input("enter string: ")
a=[]
def doubles(s):
    for i in s:
        if s[i]!=s[i+1]:
            a.append(s[i])
        else:
            continue
            
print(a)


doubles(s)'''

s="fehfeo"
print(s[4])