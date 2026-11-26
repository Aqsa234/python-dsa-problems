def LongestSubsetWithZeroSum(arr):

   hash_map = {}
   curr_sum = 0
   maxlen = 0
   for i in range(len(arr)):
         curr_sum += arr[i]
         if curr_sum == 0:
           maxlen = i + 1
         if curr_sum in hash_map:
            maxlen = max(maxlen,i-hash_map[curr_sum])
         else: 
            hash_map[curr_sum] = i     
   return maxlen
arr = [1,-1,3,2,-2,-8,1,7,10,23]
print(LongestSubsetWithZeroSum(arr))