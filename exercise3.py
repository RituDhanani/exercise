matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

result=[]
colum=len(matrix[0])

for i in range(colum):
    for row in matrix:
        result.append(row[i])

print(result)

