# items = [3, 5, 7, 9, 11, 13]
#
# value = items.pop(4)
# items.insert(1, value)
#
# print("1.", items)
#
#
# first_set = {23, 42, 65, 57, 78, 83, 29}
# second_set = {57, 83, 29, 67, 73, 43, 48}
#
# common = first_set.intersection(second_set)
#
# first_set = first_set - common
#
# print("2. Common elements:", common)
# print("Remaining first set:", first_set)
#
#
# first_set = {27, 43, 34}
# second_set = {34, 93, 22, 27, 43, 53, 48}
#
# if first_set.issubset(second_set):
#     print("3. first_set is subset of second_set")
#     first_set.clear()
#
# elif first_set.issuperset(second_set):
#     print("3. first_set is superset of second_set")
#     second_set.clear()
#
# print("first_set:", first_set)
# print("second_set:", second_set)
#
#
# month = {
#     'jan': 47,
#     'feb': 52,
#     'march': 47,
#     'April': 44,
#     'May': 52,
#     'June': 53,
#     'July': 54,
#     'Aug': 44,
#     'Sept': 54
# }
#
# values = list(set(month.values()))
#
# print("4.", values)
#
#
# sample_list = [87, 45, 41, 65, 94, 41, 99, 94]
#
# unique = tuple(set(sample_list))
#
# print("5. Tuple:", unique)
# print("Minimum:", min(unique))
# print("Maximum:", max(unique))
#
#
# club_A = {"ram", "hari", "shyam"}
# club_B = {"ram", "gita", "hari"}
#
# common = club_A.intersection(club_B)
#
# if common:
#     print("6. Common members:", common)
# else:
#     print("No overlapping members found")
#
#
# required_tasks = {"Email", "Report", "Meeting"}
# completed_tasks = {"Email", "Report"}
#
# if required_tasks.issubset(completed_tasks):
#     print("7. All tasks done")
# else:
#     print("7. Some tasks pending")
#
#
# students = {
#     "ram": "ram@gmail.com",
#     "sita": "sita@gmail.com",
#     "hari": "hari@gmail.com"
# }
#
# name = input("8. Enter student name: ")
#
# if name in students:
#     print("Email:", students[name])
# else:
#     print("Contact not found")
#
#
# shopping_list = {"Milk", "Bread", "Eggs"}
# bought = {"Bread", "Eggs"}
#
# remaining = shopping_list - bought
#
# if remaining:
#     print("9. Unbought items:", remaining)
# else:
#     print("Shopping complete")
#
#
# class_list = ["ram", "sita", "laxman"]
#
# new_student = input("10. Enter new student name: ")
#
# if new_student not in class_list:
#     class_list.append(new_student)
#     print("Student added")
# else:
#     print("Student already present")
#
# print(class_list)
#
#
# votes = ["Blue", "Red", "Blue", "Green", "Blue"]
#
# count = votes.count("Blue")
#
# if count >= 3:
#     print("11. Blue wins")
# else:
#     print("Blue did not win")
#
#
# grades = {"Ram": 92, "Sita": 88}
#
# student = input("12. Enter student name: ")
#
# if student in grades:
#     print("Grade:", grades[student])
# else:
#     print("Grade not available")
#
#
# applicant = {
#     "name": "Priya",
#     "skills": ["Java", "SQL"],
#     "experience_years": 1
# }
#
# required_skills = {"Python", "Java"}
#
# if (
#     len(required_skills.intersection(set(applicant["skills"]))) > 0
#     and applicant["experience_years"] >= 2
# ):
#     print("13. Priya qualifies")
# else:
#     print("13. Priya does not qualify")
#
#
# banned_items = {"scissors", "knife", "lighter"}
#
# weight = float(input("14. Enter baggage weight: "))
# item = input("Enter item name: ").lower()
#
# if weight <= 7 and item not in banned_items:
#     print("Bag allowed")
# else:
#     print("Bag not allowed")
#
#
# sample_dict = {
#     'emp1': {'name': 'Jhon', 'salary': 7500},
#     'emp2': {'name': 'Emma', 'salary': 8000},
#     'emp3': {'name': 'Shyam', 'salary': 500}
# }
#
# sample_dict['emp3']['salary'] = 8500
#
# print("15.", sample_dict)
#
#
# ram_items = {"pen", "book", "bag"}
# laxman_items = {"phone", "book", "shoes"}
#
# common = ram_items.intersection(laxman_items)
#
# if common:
#     print("16. They have some common items")
#     print(common)
# else:
#     print("They picked completely different items")