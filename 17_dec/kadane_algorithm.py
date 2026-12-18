# n=int(input())
# arr=list(map(int,input().split()))

# current_sum=arr[0]
# max_sum=arr[0]

# for num in range(1,n):
#     current_sum=max(arr[i],current_sum+arr[i])
#     max_sum=max(current_sum,max_sum)
# print(max_sum)

#Kadane's Algorithm (Start & End Indices)

# n=int(input())
# arr=list(map(int,input().split()))

# current_sum=arr[0]
# max_sum=arr[0]
# start=0
# end=0
# temp_start=0

# for i in range(1,n):
#     if arr[i]>current_sum+arr[i]:
#         current_sum=arr[i]
#         temp_start=i
#     else:
#         current_sum=current_sum+arr[i]
        
#     if current_sum > max_sum:
#         max_sum = current_sum
#         start = temp_start
#         end = i

# print("Maximum sum:", max_sum)
# print("Start index:", start)
# print("End index:", end)
# print("Subarray:", arr[start:end+1])



s=input()
result=""
vowels="aeiou"
for ch in range(len(s)):
    if ch in vowels:
        digit=1
        new_ch=chr(ord(ch)+digit)
        result+=new_ch
    else:
        result+=s[ch]
print(result)
    
