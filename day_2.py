#find the second element in the array using inbuuilt function
arr = [10, 20, 5, 40, 30]

arr.sort()

print(arr[-2])

#find the max and min in the list 

arr=[10,20,30,40,50]

print("Max",max(arr))
print("Min",min(arr))

#find the quotient and remainder of two numbers
a=10
b=5
print(divmod(a,b))

#calculate power of each number using map

arr=[1,2,3,4,5]
print(list(map(lambda x:x**2,arr)))


#find he absolute value of the number

a=-10
print(abs(a))

#find average of the number using sum and len

arr=[1,2,3,4,5]
total=0
for num in arr:
    total=sum(arr)/len(arr)
print(total)    

#get the input as numeric and provide output as the boolean

a=int(input())
print(bool(a))

#find the ascii value of the character
char="s"
print(ord(char))

#calculator using if else 
num_1=int(input("Enter the number: "))
num_2=int(input("Enter the number: "))

options=input("enter +,-,*,/ : ")

if options=="+":
    print(num_1+num_2)
    
elif options=="-":
    print(num_1-num_2)
    
elif options=="*":
    print(num_1*num_2)
    
elif options=="/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
        
#count the digit of the number without for loop 
digit = input()
print(len(digit))


#switch case

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

op = input("Enter operator (+, -, *, /): ")

match op:
    case "+":
        print(a+b)
    
    case "-":
        print(a-b)
        
    case "*":
        print(a*b)
        
    case "/":
        if b!=0:
            print(a/b)
        else:
            print("Invalid")
