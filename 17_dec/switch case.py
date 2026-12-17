#menu driven string operators using switch case
# sentence=input()
# print("1.convert to uppercase")
# print("2.convertto lowercase")
# print("3.reverse the string")
# print("4.count the number of words")
# print("5.replace spaces with hyphen")
# print("6.exit")

# choice=int(input())

# match choice:
#     case 1:
#         print(sentence.upper())
#     case 2:
#         print(sentence.lower())
#     case 3:
#         print(sentence[::-1])
#     case 4:
#         word=sentence.split
#         print(len(word))
#     case 5:
#         print(sentence.replace(" ","-"))
#     case 6:
#         print("Program terminated")



"""Question 2/22 – Menu-Driven E-Commerce Order Processor
Placement-style
 Easy–Medium

Scenario: E-commerce Checkout System
An online shopping platform wants to build a menu-driven order management system.

The customer enters the product price and selects an operation.
Menu
1. Calculate discount
2. Calculate GST
3. Calculate final bill
4. Check price category
5. Exit


Business rules
Choice	Requirement
1	Apply 10% discount to the product price
2	Calculate 18% GST on the product price
3	Calculate final bill after 10% discount, then add 18% GST
4	Display category: Below ₹500 = Budget, ₹500–₹2000 = Standard, Above ₹2000 = Premium
5	Exit the program
Sample input
Enter product price: 1000

1. Calculate discount
2. Calculate GST
3. Calculate final bill
4. Check price category
5. Exit

Enter choice: 3


Expected output:
Discount: 100.0
Price after discount: 900.0
GST: 162.0
Final bill: 1062.0


Your requirements
1. Use match-case.
2. Use if-elif-else inside the relevant case if needed.
3. Use variables for calculated values.
4. Handle invalid choices.
5. Don't hardcode the sample output."""

product = float(input("Enter product price: "))

print("1. Calculate discount")
print("2. Calculate GST")
print("3. Calculate final bill")
print("4. Check price category")
print("5. Exit")

choice = int(input("Enter your choice: "))

match choice:

    case 1:
        discount = product * 10 / 100
        amount = product - discount
        print("Discount:", discount)
        print("Price after discount:", amount)

    case 2:
        gst = product * 18 / 100
        print("GST:", gst)

    case 3:
        discount = product * 10 / 100
        amount = product - discount
        gst = amount * 18 / 100
        final_bill = amount + gst

        print("Discount:", discount)
        print("Price after discount:", amount)
        print("GST:", gst)
        print("Final bill:", final_bill)

    case 4:
        if product < 500:
            print("Budget")
        elif product <= 2000:
            print("Standard")
        else:
            print("Premium")

    case 5:
        print("Program terminated")

    case _:
        print("Invalid choice")