# import dis

# def hello():
#     print("Hello World")

# dis.dis(hello)


notebook_cost=45
delivery=30
student_budget=400
cost=student_budget-delivery
maximum_book=cost//notebook_cost

if maximum_book>student_budget:
    print("Not enough budget")
else:
    print("Maximum number of books that can be purchased:",maximum_book)