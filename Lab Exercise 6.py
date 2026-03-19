
# Create a script that run a condition in an if statement, Python returns True or False.
def check_grade(grade):
    # check if grade is greater than or equal 75
    if grade >= 75:
        return True
    else:
        return False

grade = int(input("Enter your grade: "))
result = check_grade(grade)

print("Result:", result)

print()

# LIST 
my_list = ["Lourenz Angel A. Orcales", 19, True]

# TUPLE 
my_tuple = ("BSIT - 1V", 1, False)

# SET 
my_set = {"Rice", 2, True}

# DICTIONARY 
my_dict = {
    "name": "Lourenz Angel A. Orcales",
    "Course and Year & Section": "BSIT - 1V",
    "age": 19,
    "is working student": False
}

print("---- Display Outputs ----")
print("List:", my_list)
print("Tuple:", my_tuple)
print("Set:", my_set)
print("Dictionary:", my_dict)

print("\n---- Accessing Data ----")
print("List name:", my_list[0])
print("Tuple course:", my_tuple[0])
print("Dictionary name:", my_dict["name"])
