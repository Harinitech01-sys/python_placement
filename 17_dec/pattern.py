#pyramid triangle

n=int(input())

for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end="")
        
    for j in range(1,2*i):
        print("*",end="")
        
    print()
    
#pascal
n = int(input())

for i in range(n):

    for j in range(n-i-1):
        print(" ", end=" ")

    num = 1

    for j in range(i+1):
        print(num, end="   ")

        num = num * (i-j) // (j+1)

    print()