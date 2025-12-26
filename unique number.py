def unoique(a):
    n=len(a)
    d={}
    for i in range(n):
        if a[j]in d:
            d[a[i]]+=1
        else:
            d[a[i]]=1
    print(d)
    for key,value in d.itam():
        if value==1:
            return key
a=[1,2,4,5,2,3,5,2,4,5,1,9,3]