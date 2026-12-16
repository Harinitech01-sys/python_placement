#print number from 1 to 100

for num in range(1,101):
    print(num)
    
#print all even number from 1 to 100

for num in range(1,101):
    if num % 2==0:
        print(num)
        
#print all odd number from 1 to 100       
for num in range(1,101):
    if num % 2!=0:
        print(num)

#print sum from 1 to n
n=int(input("Enter a number: "))
sum=0
for i in range(1,n+1):
    sum+=i
print("Sum of numbers from 1 to",n,"is:",sum)


#multiplication table

n=int(input())

for i in range(1,11):
    print(n,"x",i,"=",n*i)
    
#factoral of a number
n=int(input())
fact=1

for i in range(1,n+1):
    fact*=i
    
print("factorial",fact)


#count digit

n=int(input())
count=0

while n>0:
    n=n//10
    count+=1

print(count)


#right triangle

n=int(input())

for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end="")
    print()
    
#reverse the number

n=int(input())

n=int(str(n)[::-1])

print(n)


#say the number whether it is prime or not

n=int(input())
is_prime=True

if n==1:
    is_prime=False
else:
    for i in range(2,n):
        if n%i==0:
            is_prime=False
            break

if is_prime:
    print(n,"is a prime number")
else:
    print(n,"is not a prime number")
    