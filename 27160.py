s={'STRAWBERRY':0,'BANANA':0,'LIME':0,'PLUM':0}
N=int(input())
for i in range(N):
    a,b=input().split()
    s[a]+=int(b)
for i in s.keys():
    if s[i]==5:
        print('YES')
        exit()
print('NO')