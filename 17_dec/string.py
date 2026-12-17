"""
Problem: Duplicate Character Detection in a Customer Username System
Company scenario: Zoho  TCS  Infosys-style coding assessment

A company is developing a username validation system. When users register on its platform, the system needs to identify whether their username contains any repeated characters.

For example, if a user enters programming, the character r, g, and m appear more than once.

Your task is to develop a Python program that identifies and displays all characters that occur more than once in the given username.
Problem statement
You are given a string S containing lowercase English letters.

Identify all characters that appear more than once and print each repeated character only once, in the order of its first repeated occurrence.
Input format
- A single string representing the username.
Output format
- Print all characters that occur more than once.
- If no character is repeated, print No Repeated Characters.
Sample test cases
Test Case 1

INPUT
programming


OUTPUT
r g m


Test Case 2

INPUT
developer


OUTPUT
e


Test Case 3

INPUT
python


OUTPUT
No Repeated Characters


Test Case 4

INPUT
aabbccdd


OUTPUT
a b c d



Constraints
1.
2. The string contains lowercase English letters.
3. Each repeated character must be printed only once.
4. Maintain the original order of characters."""
# s=input()
# freq={}
# unique=[]
# for ch in s:
#     freq[ch]=freq.get(ch,0)+1

# for ch in s:
#     if freq[ch]>=2 and ch not in unique:
#        unique.append(ch)
       
# print(*unique)

#anagram

# s=input()
# t=input()

# freq_1={}
# freq_2={}
# for ch in s:
#     freq_1[ch]=freq_1.get(ch,0)+1
    
# for ch in t:
#     freq_2[ch]=freq_2.get(ch,0)+1
    
# if freq_1==freq_2:
#     print("Anagram")
# else:
#     print("Not anagram")
    
    
    
#character frequency

# s=input()
# freq={}


# for ch in s:
#     freq[ch]=freq.get(ch,0)+1
    
# print(freq)
    
    
#Scenario: Resume Screening System
"""Company scenario: Zoho / TCS / Accenture-style coding assessment

A company is developing an AI-powered resume screening system.

The system receives a paragraph from a candidate's resume and analyzes the words used in it.

As part of text analysis, the system must identify the shortest word in the given paragraph.

You are assigned to implement this feature.
Problem statement
Given a sentence containing multiple words, find and print the shortest word.

If multiple words have the same minimum length, print the word that appears first.
Input format
A single line containing a sentence.
Output format
Print the shortest word.
"""
s=input()
s=s.split()

