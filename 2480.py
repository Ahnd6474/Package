l=list(map(int,input().split()))
if l[0]==l[1]==l[2]:
    print(l[0]*1000+10000)
elif l[0]==l[1]or l[2]==l[0]:
    print(l[0]*100+1000)
elif l[1]==l[2]:
    print(l[1]*100+1000)
else:
    print(max(l)*100)