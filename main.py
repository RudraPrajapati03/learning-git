import json

File_Name = "student.json"
print("feature-login Branch")

def load_stu():
    try:
        with open(File_Name,"r") as file:
            return json.load(file)
    except:
        return[]
    
def save_stu(students):
    with open(File_Name,"w") as file:
        return json.dump(students,file,indent=4)
    
def add_stu():
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")

    students = load_stu()
    student = {"name":name,"age":age}

    students.append(student)
    save_stu(students)
    print("Student Added Succesfully!!!")

def view_stu():
    students=load_stu()

    if len(students) == 0:
        print("No Student Found!!!!!")
        return
    
    for i,student in enumerate(students,start=1):
        print(f"{i}.{student['name']} - Age: {student['age']}")

def delete_stu():
    students=load_stu()

    if len(students) == 0:
        print("No Student Found!!!")
        return
    for i,student in enumerate(students,start=1):
        print(f"{i}. {student['name']} - Age {student['age']}")
    
    try:
        index=int(input("Enter Student number to delete: ")) - 1
        if 0 <= index<len(students):
            removed=students.pop(index)
            save_stu(students)
            print(f"{removed['name']} deleted successdully!!!")
            print("Thank Youu")
        else:
            print("Invalid Student Number!!!!")
            print("git day 5")

    except ValueError:
        print("Pleaes Enter a valid Number")

while True:
    print("---- Student Managment System ----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit ")

    choice=input("Enter Your Choice: ")

    if choice == "1":
        add_stu()
    elif choice == "2":
        view_stu()
    elif choice == "3":
        delete_stu()
    elif choice == "4":
        print("Exiting Program!!!!!")
        break
    else:
        print("Invalid Input(Please Enter between 1 to 4)")
        print("Thank You")