l=[2,0,4,3,7,0,5,6,0,7]
for i in l:
    if i==0:
        l.remove(i)
        l.append(0)
print(l)    