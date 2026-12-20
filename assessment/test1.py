# n=int(input())
# arr=list(map(int,input().split()))
# k=3

# window_sum=sum(arr[:k])
# maximum_window=window_sum
# for i in range(k,len(arr)):
#     window_sum=window_sum-arr[i-k]+arr[i]
    
#     maximum_window=max(window_sum,maximum_window)
    
# print(maximum_window)

# n=int(input())
# arr=list(map(int,input().split()))
# target=int(input())

# left=0
# right=len(arr)-1

# while left<right:
#     if arr[left]+arr[right]==target:
#         print(left,right)
    
#         left+=1
#         right-=1
        
#     elif arr[left]+arr[right]>target:
#         right-=1
    
#     else:
#         left+=1


# n=int(input())
# arr=list(map(int,input().split()))

# total=sum(arr)
# left_sum=0


# for i in range(len(arr)):
#     right_sum=total-left_sum-arr[i]
    
#     if left_sum==right_sum:
#         print(i)
#         break
    
#     left_sum+=arr[i]
# else:
#     print(-1)

n=int(input())
arr=list(map(int,input().split()))
count = 1
maximum = 1

for i in range(1, len(arr)):
    previous = arr[i-1]

    if arr[i] >= previous:
        count += 1
    else:
        count = 1

    if count > maximum:
        maximum = count

print(maximum)