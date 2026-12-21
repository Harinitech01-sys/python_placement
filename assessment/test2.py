# n=int(input())
# arr=list(map(int,input().split()))
# maximum=0
# for i in range(len(arr)):
#     for j in range(i+1,len(arr)):
        
#         total=abs(arr[i]-arr[j])+abs(i-j)
    
    
#         if maximum<total:
#            maximum=total
# print(maximum)


# arr=list(map(int,input().split()))

# current_window=arr[0]
# maximum_window=arr[0]

# for i in range(1,len(arr)):
#     current_window=max(arr[i],current_window+arr[i])
#     maximum_window=max(current_window,maximum_window)
    
# print(maximum_window)
    
# n=int(input())
# arr=list(map(int,input().split()))

# left_sum=0


# for i in range(len(arr)):
#     total=total+i
    
#     right_sum=total-left_sum-arr[i]
    
    
#     if right_sum==left_sum:
#         print(arr[i])
#         break
#         left_sum+=arr[i]
#     else:
#         print(-1)

# s=input()

# freq={}
# for ch in s:
#     freq[ch]=freq.get(ch,0)+1
    
# for i in range(len(s)):
#     if freq[s[i]] == 1:
#         print(i)
#         break
# else:
#     print(-1)
    
    
# arr=list(map(int,input().split()))
# freq={}
# result=[]
# for num in arr:
#     freq[num]=freq.get(num,0)+1
    
# for num in arr:
#     if freq[num]==1:
#         result.append(num)
        
# print(*sorted(result))

# n,k=map(int,input().split())
# arr=list(map(int,input().split()))
# window_size=sum(arr[:k])
# maximum=window_size

# for i in range(k,len(arr)):
#     window_size=window_size-arr[i-k]+arr[i]
#     maximum=max(maximum,window_size)
# print(maximum) 

# arr = list(map(int, input().split()))

# total = 1
# maximum = 1

# for i in range(1, len(arr)):

#     if arr[i] >= arr[i-1]:
#         total += 1
#     else:
#         total = 1

#     maximum = max(maximum, total)

# print(maximum)

amount=int(input())

if amount<1000:
    price=0
elif 1000<=amount<=4999:
    price=amount*(10/100)
elif 5000<=amount<=9999:
    price=amount*(20/100)
elif amount>=10000:
    price=amount*(30/100)
else:
    print("amountinvalid")

print(amount-price)