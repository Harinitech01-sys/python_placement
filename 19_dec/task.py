#magic number

# n=int(input())
# magic=[[0]*n for _ in range(n)]
    
# i=0
# j=n//2

# for num in range(1,(n*n)+1):
#     magic[i][j]=num
    
#     new_i=(i-1)%n
#     new_j=(j-1)%n

#     if magic[new_i][new_j]!=0:
#         i=(i+1)%n

#     else:
#        i=new_i
#        j=new_j
    
# for rows in magic:
#     print(*rows)

#rotate array b left
# n=int(input())
# arr=list(map(int,input().split()))
# k=int(input())

# print(arr[k:]+arr[:k])

#UNION
# n=int(input())
# arr1=list(map(int,input().split()))
# n=int(input())
# arr2=list(map(int,input().split()))
# result=set(arr1).union(set(arr2))
# print(*sorted(result))


#INTERSECTION
# n=int(input())
# arr1=list(map(int,input().split()))
# n=int(input())
# arr2=list(map(int,input().split()))
# result=set(arr1).intersection(set(arr2))
# print(*sorted(result))

#even and odd
# n=int(input())
# arr=list(map(int,input().split()))

# even=[]
# odd=[]

# for num in arr:
#     if num %2==0:
#         even.append(num)
#     else:
#         odd.append(num)
# print(even)
# print(odd)

#togglecase

# s=input()
# print(s.swapcase())

#most frequent occuring character

# s=input()
# freq={}
# maximum=0
# result=""
# for ch in s:
#     freq[ch]=freq.get(ch,0)+1
    
# for ch in s:
#     if freq[ch]>maximum:
#         maximum=freq[ch]
#         result=ch
# print(result)

# n = int(input())
# s = []

# for i in range(n):
#     s.append(input())

# prefix = s[0]

# for word in s[1:]:
#     while not word.startswith(prefix):
#         prefix = prefix[:-1]

#         if prefix == "":
#             break

# print(prefix)

# s=input()
# stack=[]

# pairs={')':'(',
#        ']':'[',
#        '}':'{'}

# for ch in s:
#     if ch in pairs:
#         if not stack:
#             print("false")
            
#         if stack[-1]==pair(ch):
#             stack.pop()
#         else:
#             print("false")
#     else:
#         stack.append(ch)

# if len(stack)==0:
#     print("True")
# else:
#     print("false")
    
# arr=list(map(int,input().split()))
# minimum=arr[0]
# maximum=0

# for prices in arr:
#     if arr[prices]<minimum:
#         minimum=prices
#         profit=prices-minimum
      
#     if maximum<profit:
#         maximum=profit
# print(maximum)

# arr1=list(map(int,input().split()))
# arr2=list(map(int,input().split()))
# print(set(arr1).union(set(arr2)))

# arr1 = list(map(int, input().split()))
# arr2 = list(map(int, input().split()))

# arr = arr1 + arr2
# arr.sort()

# print(*arr)

# s=input()
# print(a.swapcase())

# s=input()
# s = "101101"
# print(int(s, 2))


# s = input()

# values = {
#     'I': 1,
#     'V': 5,
#     'X': 10,
#     'L': 50,
#     'C': 100,
#     'D': 500,
#     'M': 1000
# }

# total = 0

# for i in range(len(s)):
#     if i+1<len(s) and values[s[i]]<values[s[i+1]]:
#         total-=values[s[i]]
#     else:
#         total-=values[s[i]]
# print(total)



# n=int(input())
# num=1
# for i in range(1,n):
#     for j in range(1,i+1):
#         print(num,end="")
#     print()    

# n=int(input())
# result=""
# while n >0:
#     digit=n%10
    
# s = input()
# t = input()

# maximum = 0

# for i in range(len(s)):
#     for j in range(len(t)):
#         x = i
#         y = j
#         count = 0

#         while x < len(s) and y < len(t) and s[x] == t[y]:
#             x += 1
#             y += 1
#             count += 1

#         maximum = max(maximum, count)

# print(maximum)





# s = input()

# count = 1
# res = ""

# for i in range(1, len(s)):
#     if s[i-1] == s[i]:
#         count += 1
#     else:
#         res += s[i-1] + str(count)
#         count = 1

# if len(s) > 0:
#     res += s[-1] + str(count)

# print(res)

# arr=list(map(int,input().split()))
# maximum=arr[-1]
# result=[maximum]

# for i in range(len(arr)-2,-1,-1):
#     if arr[i]>maximum:
#         maximum=arr[i]
#         result.append(maximum)
# result.reverse()
# print(*result)


