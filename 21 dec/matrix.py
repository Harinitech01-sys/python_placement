r,c=map(int,input().split())
matrix=[]

for i in range(r):
  row=list(map(int,input().split()))
  matrix.append(row)
#printing matrix
print("--output ofmatrix--")
for i in range(r):
  for j in range(c):
    print(matrix[i][j],end=" ")
  print()
#sum of each row
print("---sum of each row---")
for i in range(len(matrix)):
  total=0
  for j in range(len(matrix[i])):
    total+=matrix[i][j]
  print(total)

#sum of each column

print("---sum of each column---")
for j in range(len(matrix[i])):
  total=0
  for i in range(len(matrix)):
    total+=matrix[i][j]
  print(total)

#find second largest number in the matrix
print("---second largest number---")
largest=float('-inf')
second=float('-inf')
for i in range(len(matrix)):
  for j in range(len(matrix[j])):
    num=matrix[i][j]


    if num>largest:
      second=largest
      largest=num
    elif num>second and num!=largest:
      second=num
print(second)
    
#main diagonal
print("--main diagonal--")   
for i in range(r):
    for j in range(c):
        if i==j:
            print(matrix[i][j])
#secondary diagonal
print("--secondary diagonal--")
for i in range(r):
    for j in range(c):
        if i+j==c-1:
            print(matrix[i][j])