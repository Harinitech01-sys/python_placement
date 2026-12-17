"""Scenario 1 – Transaction Amount Validation
Company-level practice
 String → Integer


Problem statement

A payment application receives transaction amounts as strings because the data comes from an external API.

You are given a string s representing a transaction amount.

Convert it into an integer while following these rules:
1. Remove leading and trailing spaces.
2. The string may begin with + or -.
3. If the string contains non-digit characters after the optional sign, print Invalid.
4. If the string is empty after removing spaces, print Invalid.
5. Otherwise, print the converted integer.
Example 1
Input:
"  -2450  "

Output:
-2450


Example 2
Input:
"12a50"

Output:
Invalid


Example 3
Input:
"+3500"

Output:
3500"""

s=input()

