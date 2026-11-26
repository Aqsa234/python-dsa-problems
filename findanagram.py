

def isanagram(s,t):
    x = ''.join(sorted(s))
    y = ''.join(sorted(t))
    print(x,y)
    if x == y:
        return True

s = 'anagram'
t= 'nagaram'
print(isanagram(s,t))       