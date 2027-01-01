d=dict()
a=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
j=0

for i in a:
    j+=1
    d[i]=j
n=int(input())
l=list(input())
s=0
for i in range(n):
    s+=d[l[i]]*(31**i)
print(s%1234567891)