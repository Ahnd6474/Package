def middle(l,key=None):
    length = len(l)
    t,p=length//2-1,length//2+1
    if key is None:
        key=lambda x:sum(x)
    val=[]
    ut,up=0,0
    while True:
        val.append(key(l[t:p]))
        if t >0:
            x = l[t - 1]
        else:
            ut=1
            x=-float('inf')
        if p<length-1:
            y=l[p+1]
        else:
            up=1
            y=-float('inf')
        if x>y:
            t-= 0 if ut else 1
        else:
            p+= 0 if up else 1
        if up and ut:
            break
    return max(val)


def divide_and_conquer(l, key=None):
    length = len(l)
    if key is None:
        key=lambda x: sum(x)
    if length == 0:
        return
    if length == 1:
        return key(l)
    if length >1:
        return max(divide_and_conquer(l[length//2:], key),divide_and_conquer(l[:length//2], key),middle(l,key))

def main():
    n=int(input())
    l=[]
    for i in range(n):
        l.append(int(input()))
    print(divide_and_conquer(l,key=lambda x:len(x)*min(x)))

main()
