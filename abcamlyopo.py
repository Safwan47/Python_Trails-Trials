def largestringwithoutdupe(X):  
    a=[]
    y=[]   
    for i in X:
        if i not in a:
            a.append(i)

        else:
            y.append(a.copy())
            a.clear()
            a.append(i)
    if a:
        y.append(a.copy())
        y.sort(reverse=True)
    return y

    for i in y[0]:
        string=string + i
    return string

X="abcaxyzabc"
print(largestringwithoutdupe(X))