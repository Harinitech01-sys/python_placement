# import math
# n=int(input())
# k=int(input())
# c=int(input())
# b=int(input())

# N=math.ceil(n/k)
# total=N*c
# print(N)
# print(total)

# if b<total:
#     print("Budget exceeded")
# else:
#     print(b-total)
    
# n = int(input())
# arr = list(map(int, input().split()))

# maximum = 0

# for i in range(len(arr)-1):
#     for j in range(i+1, len(arr)):
#         total = arr[j] - arr[i]

#         if total > maximum:
#             maximum = total

# print(maximum)    


# s=input()
# vowels='aeiouAEIOU'
# count=0
# for ch in s:
#     if ch in vowels:
#         count+=1
# print(count)


# n=int(input())
# sum=0
# while n>0:
#     digit=n%10
#     if digit%2==0:
#         sum+=digit
#     n=n//10
    
# print(sum)

# n=int(input())
# arr=list(map(int,input().split()))
# freq={}
# max=0
# for num in arr:
#     freq[num]=freq.get(num,0)+1
  
# for num in arr:
#     if freq[num]>max:
#         max=freq
# print(max)  


# a = input()
# b = input()

# freq1 = {}
# freq2 = {}

# for ch in a:
#     freq1[ch] = freq1.get(ch, 0) + 1

# for ch in b:
#     freq2[ch] = freq2.get(ch, 0) + 1

# if freq1 == freq2:
#     print("Anagram")
# else:
#     print("Not anagram")

# n=int(input())
# arr=list(map(int,input().split()))
# target=int(input())

# left=0
# right=len(arr)-1

# while left<right:
#    if arr[left]+arr[right]==target:
#        print("Yes")
#        break
#    elif arr[left]+arr[right]<target:
#        right-=1
#    elif arr[left]+arr[right]>target:
#        left+=1
#    else:
#        print(-1)

arr=list(map(int,input().split()))
arr=set(arr)
maximum=0
for num in arr:
    if num-1 not in s:
        count=1
        current=num
        
    while current+1 in s:
        current+=1
        count+=1
        
    if count>maximum:
        maximum=count
print(maximum)