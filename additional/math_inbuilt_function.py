"""Your Question 1
A delivery company records the difference between the expected delivery time and the actual delivery time.

You are given:
- Expected delivery time = 45 minutes
- Actual delivery time = 62 minutes
Write a Python program that calculates the absolute difference between these two values using abs().

Requirements:
1. Store both values in variables.
2. Calculate the difference using abs().
3. Print the result."""

# actual=62
# expected=45
# print(abs(actual-expected))


"""Your Question 2
A student receives these marks:
- Subject 1: 85
- Subject 2: 78
- Subject 3: 92
Calculate the average and display it rounded to 2 decimal places.

Requirements:
1. Store the three marks.
2. Calculate the average.
3. Use round() to keep 2 decimal places.
4. Print the result."""

#a=85
#b=78
#c=92
#average=sum([a,b,c])/3
#print(round(average,2))


"""Your Question 3
A computer system calculates the storage capacity of a memory block.

The capacity is calculated as:

\text{Capacity} = 2^n

You are given n = 5.

Write a Python program that:
1. Stores n = 5.
2. Uses the pow() function to calculate the capacity.
3. Prints the result."""

# capacity=2
# n=int(input())

# print(pow(capacity,n))

"""A student receives marks in five subjects:

78, 92, 65, 88, 74

Write a Python program to:
1. Store the marks in a list.
2. Find the highest mark using max().
3. Find the lowest mark using min().
4. Print both results."""

# arr=[78,92,65,88,74]
# print(max(arr))
# print(min(arr))

"""A shopping application stores the prices of four products:

120, 250, 80, 150

Write a Python program to:
1. Store the prices in a list.
2. Calculate the total price using sum().
3. Calculate the average price using /.
4. Print both the total and average."""

"""arr = [120, 250, 80, 150]

total = sum(arr)
average = total / len(arr)

print("Total:", total)
print("Average:", average)
"""


"""Your Question 6
A shop has 47 chocolates. They must be packed into boxes, with 6 chocolates in each box.

Write a Python program using divmod() to find:
1. Number of completely filled boxes.
2. Number of chocolates left over."""


# print(divmod(47,6))

"""A square-shaped garden has an area of 196 square metres.

Write a Python program to find the length of one side using math.sqrt().

Remember:
- Import the math module.
- Store the area in a variable.
- Calculate the square root.
- Print the side length.
Try it independently. I'll check your code!"""

# import math
# num=input()
# print(math.sqrt(num))
# print(math.ceil(num))
# print(math.floor(num))


"""165 students, 40 students per bus.

Write a separate program using math.ceil() to calculate the number of buses. Try it yourself!"""

# print(math.ceil(165/40))

# import math
# total_student=int(input())

# bus=40
# bus_ticket=250
# budget=45000

# no_of_bus=math.ceil(total_student/bus)
# print(no_of_bus)

# total_cost=no_of_bus*bus_ticket
# print(total_cost)
# remaining=budget-total_cost
# print(remaining)

# print(math.sqrt(total_student))
# print(abs(budget-total_cost))


"""A student enters their marks in three subjects through the keyboard. The values are received as strings.

Write a Python program to:
1. Accept three marks using input().
2. Convert them into integers.
3. Calculate the total.
4. Calculate the average using /.
5. Print the total and average.
Try writing the complete code yourself. I'll evaluate it before we move to the next conversion concept."""

# mark1,mark2,mark3=map(int,input().split())
# mark2=int(mark2)
# mark3=int(mark3)
# total=sum([mark1,mark2,mark3])
# average=total/3
# print(total)
# print(average)


# username=input()

# if username.isalpha() and len(username)>=6:
#     print("Valid Username")
# else:
#     print("Invalid Username")

# n=int(input())
# arr=list(map(int,input().split()))
# total=0
# result=[]

# for i in range(len(arr)):
#     total=sum(arr[:i+1])
#     result.append(total)
# print(result)



# n=int(input())
# arr=list(map(int,input().split()))
# count=0
# for i in range(1,len(arr)):
#     previous=arr[i-1]
#     if arr[i]>=previous:
#         count+=1
# print(count)

# arr=list(map(int,input().split()))

# freq={}

# for num in arr:
#     freq[num]=freq.get(num,0)+1
    
 
# for num in arr:
#     if freq[num] == 1:
#         print(num)
#         break
# else:
#     print(-1)

n = int(input())
arr = list(map(int, input().split()))

num = 1

while True:
    if num not in arr:
        print(num)
        break
    num += 1