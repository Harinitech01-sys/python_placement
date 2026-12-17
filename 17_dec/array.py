#move zero to the end
# arr=list(map(int,input().split()))
# zero=[]
# result=[]

# for element in arr:
#     if element==0:
#         zero.append(element)
#     else:
#         result.append(element)
# print(result+zero)

#freq of an element
"""Question 1 – Frequency of an element
Scenario: E-commerce Inventory Monitoring System

An e-commerce company maintains a list of product IDs scanned during warehouse stock verification.

The inventory team wants to find how many times a particular product ID appears in the scanned records.

Problem: Given an array of product IDs and a target product ID, count the occurrences of the target.

Input
8
101 102 103 101 104 101 105 102
101


Output
3


Explanation: Product ID 101 appears 3 times.

Your task: Write the Python solution independently."""

# n=int(input())
# arr=list(map(int,input().split()))

# target=int(input())
# freq={}

# for num in arr:
#     freq[num]=freq.get(num,0)+1
  
# for num in arr:  
#     if num==target:
#         count=freq[num]
# print(count)


#merge sorted array 

# arr_1=list(map(int,input().split()))
# arr_2=list(map(int,input().split()))
# n=len(arr_1)
# m=len(arr_2)
# result=[]
# i=0
# j=0 

# while i<n and j<m:
#     if arr_1[i]<arr_2[j]:
#         result.append(arr_1[i])
#         i+=1
#     else:
#         result.append(arr_2[j])
#         j+=1

# while i<n:
#     result.append(arr_1[i])
#     i+=1

# while j<m:
#     result.append(arr_2[j])
#     j+=1
    
# print(*result)
    
    
"""Question 3 – Find the Equilibrium Index
Original placement-style practice
 Prefix Sum

Scenario: Workforce Resource Allocation System
A company distributes its workload across different departments. Each array element represents the workload assigned to a department.

The management wants to identify a department where:

Sum of workloads before that department = Sum of workloads after that department.

That position is called the Equilibrium Index.
Problem statement
Given an array of integers, find the index where the sum of elements on the left equals the sum of elements on the right.
- Use 0-based indexing.
- If no equilibrium index exists, print -1.
Sample input
5
1 3 5 2 2


Expected output
2


Explanation
1 + 3 = 4
Left sum
5
Index 2
2 + 2 = 4
Right sum

4 = 4
Equilibrium index = 2

Your task
Try writing the Python code independently.

Hint: Think about these three variables:
1. total – sum of the entire array.
2. left_sum – sum of elements before the current index.
3. right_sum – total minus left sum minus current element.
Don't use nested loops if you can solve it in one traversal."""


# arr=list(map(int,input().split()))

# total=sum(arr)
# left_sum=0

# for i in range(len(arr)):
#     right_sum=total-left_sum-arr[i]
    
#     if left_sum==right_sum:
#         print(i)
        
#     left_sum+=arr[i]


"""## **Question 4 – Find Duplicate Elements in an Array**



Original placement-style practice

Hash Set / Dictionary



### **Scenario: Employee Attendance Audit System**

A company maintains employee IDs recorded when employees enter the office.

Due to repeated scanning, some employee IDs appear multiple times.

The HR team wants to identify all employee IDs that occur more than once.

### **Problem statement**

Given an array of employee IDs, print all duplicate elements **only once**, in the order they first become duplicates.

### **Sample input**

```
10
201 202 203 201 204 202 205 203 206 202
```

### **Expected output**

```
201 202 203
```

### **Explanation**

| Employee ID | Frequency | Duplicate? |
| ----------- | --------- | ---------- |
| 201         | 2         | Yes        |
| 202         | 3         | Yes        |
| 203         | 2         | Yes        |
| 204         | 1         | No         |
| 205         | 1         | No         |
| 206         | 1         | No         |

### **Your task**

Try solving independently.

**Think about these two sets:**

- `seen` – stores IDs already encountered.
- `duplicates` – stores IDs already identified as duplicates.

Remember: If an ID appears three or more times, print it only once.

Send your Python code. I'll evaluate your logic before showing the complete solution."""

# n = int(input())
# arr = list(map(int, input().split()))

# freq = {}
# duplicates = set()

# for num in arr:
#     freq[num] = freq.get(num, 0) + 1

#     if freq[num] >= 2 and num not in duplicates:
#         print(num, end=" ")
#         duplicates.add(num)


"""Given an unsorted array of integers, find the length of the longest sequence of consecutive numbers.
Input:
6
100 4 200 1 3 2
Output:
4
Explanation: The longest consecutive sequence is 1, 2, 3, 4.
Conditions:
Don't use sort().
Try to achieve O(n) time complexity.
Return the length, not the sequence.
Try independently. This is a useful interview-level array and set problem.
n = int(input())
arr = list(map(int, input().split()))

s = set(arr)
maximum = 0

for num in s:
    if num - 1 not in s:
        count = 1
        current = num

        while current + 1 in s:
            current += 1
            count += 1

        if count > maximum:
            maximum = count

print(maximum)
"""

#best time to buy and sell stock

prices = [7,1,5,3,6,4]

minimum=prices[0]
maximum=0

for price in prices:
    if price<minimum:
        minimum=price
    profit =price-minimum
    
    
    if maximum<profit:
        maximum=profit
print(maximum)
    