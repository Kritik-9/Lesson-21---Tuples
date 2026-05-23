def palindr(r):
    e = len(r)-1
    s = 0
    while s>e:
        if r[s]!=r[e]:
            return False
        s+=1
        e-=1
    return True
r = (0, 1, 3, 4, 9, 4, 3, 1, 0)
if palindr(r):
    print("It's a flip-flop!")
else:
     print("It's not a flip-flop!")