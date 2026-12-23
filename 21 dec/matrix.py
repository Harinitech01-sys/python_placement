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
            
            
r, c = map(int, input().split())

matrix = []

for i in range(r):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(r):
    matrix[i].sort()

for i in range(r):
    print(*matrix[i])
    
    
r, c = map(int, input().split())

matrix = []

for i in range(r):
    row = list(map(int, input().split()))
    matrix.append(row)

found = False

for i in range(r):

    minimum = min(matrix[i])

    for j in range(c):

        if matrix[i][j] == minimum:

            is_saddle = True

            for k in range(r):
                if matrix[k][j] > minimum:
                    is_saddle = False
                    break

            if is_saddle:
                print(minimum)
                found = True
                break

    if found:
        break

if not found:
    print("No saddle point")
    r, c = map(int, input().split())

matrix = []

for i in range(r):
    row = list(map(int, input().split()))
    matrix.append(row)

for i in range(r):
    for j in range(c):

        if i == 0 or i == r-1 or j == 0 or j == c-1:
            print(matrix[i][j], end=" ")