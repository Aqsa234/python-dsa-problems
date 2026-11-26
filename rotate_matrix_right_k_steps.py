def rotateRightByK(row, k):

    row.reverse()

    row[:k] = row[:k][::-1]

    row[k:] = row[k:][::-1]
    

def rotateMatRight(mat, n, m, k):
    result = []
    # Effective rotations

    k = k % m
    for i in range(n):
        
        rotateRightByK(mat[i], k)

        for element in mat[i]:

            result.append(element)


    return result

mat = [[10,20,30,00],[40,50,60,12],[70,80,90,13]]
m = len(mat)
n = len(mat[0])
k = 1
print(rotateMatRight(mat,n,m,k))