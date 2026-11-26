
def longest_consective_subsq(arr):
    numsset = set(arr)
    longest = 0
    for n in arr:
        if (n-1) not in numsset:
            length = 0
            while(n+length) in numsset:
                length += 1
        longest = max(longest,length)
    return longest            
               



arr= [33,20,34,30,35]
print(longest_consective_subsq(arr))