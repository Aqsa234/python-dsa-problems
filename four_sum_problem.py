


def four_sum_probelm(arr,target):
    nums = list(set(arr))
    nums.sort()
    n = len(nums)
    ans = []
     # calculating the quadruplets:
    for i in range(n):
        # avoid the duplicates while moving i:

        for j in range(i + 1, n):
            # avoid the duplicates while moving j:

            # 2 pointers:
            k = j + 1
            l = n - 1
            while k < l:
                _sum = nums[i] + nums[j] + nums[k] + nums[l]
                if _sum == target:
                    temp = [nums[i], nums[j], nums[k], nums[l]]
                    ans.append(temp)
                    k += 1
                    l -= 1

                    # skip the duplicates:
                    while k < l and nums[k] == nums[k - 1]:
                        k += 1
                    while k < l and nums[l] == nums[l + 1]:
                        l -= 1
                elif _sum < target:
                    k += 1
                else:
                    l -= 1

    return ans

arr= [-2,12,-1,1,20,1]
target = 20
print(four_sum_probelm(arr,target))                  

       
