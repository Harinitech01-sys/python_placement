# s = input()
# s = s.split()

# shortest = len(s[0])
# result = s[0]

# for word in s:
#     count = len(word)

#     if shortest > count:
#         shortest = count
#         result = word

# print(result)


 
# product_code=input()
# result=""
# for i in product_code:
#    if i.isdigit():
#        result+=i
# print(result)
       
  
  
  
# s=input()
# print(int(s))


# s = input()

# result = 0

# for ch in s:
#     digit = ord(ch) - ord('0')
#     result = result * 10 + digit

# print(result)


# n = int(input())

# values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]

# symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

# result = ""

# for i in range(len(values)):
#     while n >= values[i]:
#         result += symbols[i]
#         n -= values[i]

# print(result)

# s = input()
# t = input()

# if len(s) != len(t):
#     print(False)
# else:
#     mapping = {}
#     reverse = {}
#     result = True

#     for i in range(len(s)):
#         if s[i] in mapping:
#             if mapping[s[i]] != t[i]:
#                 result = False
#                 break
#         else:
#             mapping[s[i]] = t[i]

#         if t[i] in reverse:
#             if reverse[t[i]] != s[i]:
#                 result = False
#                 break
#         else:
#             reverse[t[i]] = s[i]

#     print(result)


n = int(input())

# # Upper half
# for i in range(1, n+1):
#     print("*" * i + " " * (2*(n-i)) + "*" * i)

# # Lower half
# for i in range(n-1, 0, -1):
#     print("*" * i + " " * (2*(n-i)) + "*" * i)


arr = [1, 0, -1, 0, -2, 2]
target = 0

n = len(arr)
result = []

for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            for l in range(k + 1, n):

                total = arr[i] + arr[j] + arr[k] + arr[l]

                if total == target:
                    quad = sorted([arr[i], arr[j], arr[k], arr[l]])

                    if quad not in result:
                        result.append(quad)

print(result)