N,M=map(int,input().split())
d=dict()
for i in range(N):
    a=input()
    if len(a)>=M:
        d[a]= d[a]+1 if a in d else 1
k=list(d.keys())
k.sort(key=lambda x: (-d[x],-len(x),x))

for i in k:
    print(i)