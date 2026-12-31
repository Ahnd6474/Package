def ranking(l,d,h):
    if h is not None:
        s=1
    for r in l:
        if d[h] in range(d[r[0]]-10,d[r[0]]+11):
            if s==1:
                if len(r)<m:
                    r.append(h)
                    s=0
            else:
                continue
    if s==1:
        l.append([h])
    return l

p,m=map(int,input().split())
l=[]
player=dict()
for i in range(p):
    v,k=input().split()
    v=int(v)
    player[k]=v
    l=ranking(l,player,k)
for i in l:
    if len(i)==m:

        print('Started!')

    else:
        print('Waiting!')
    i.sort()
    for j in i:
        print(player[j], j)

