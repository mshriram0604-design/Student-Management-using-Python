def menu():
    print("1. Add student")
    print("2. View students")
    print("3. Search student")
    print("4. Delete student")
    print("5. Exit")
    while True:
        try:
            opt = int(input("Enter the option: "))
            if (opt>=6 or opt<=0):
                raise ValueError("Invalid option!!")
                
        except ValueError:
            print("Enter a valid option")
        else:
            return opt
student = list()
def add_student():
    while True:
        students = dict()
        while True:
            try:
                students["name"]=str(input("Enter the student name: "))
                if (students["name"]==""):
                    raise ValueError("Enter something")
            except ValueError:
                print("Enter somthing")
            else:
                break
        while True:
            try:
               students["age"]=int(input("Enter the age of the student: "))
               if (students["age"]<=0):
                   raise ValueError("The age cannot be negative")
            except ValueError:
               print("Enter a valid age")
            else:
                break
        while True:
            try:
                students["department"]=str(input("Enter the department: "))
                if (students["department"]==""):
                    raise ValueError("Enter something")
            except ValueError:
                print("Enter somthing")
            else:
                break
        print("Student added!!")
        student.append(students)
        with open("student.txt","a") as file:
            file.write(f"{students['name']}\t\t\t{students['age']}\t\t\t{students['department']}\n")
        n = str(input("Do you want to continue: "))
        if (n.lower() == 'yes'):
            pass
        else:
            break
def view_students():
    try:
        with open("student.txt","r") as file:
            var=file.read()
            if(var==''):
                raise ValueError("No students found")
    except ValueError:
        print("No student found")
    else:
        print(var)
def search_student():
    while True:
        try:
            nam = input("Enter the name of the student to view: ")
            if(nam == "" ):
                raise ValueError("Enter something")
        except ValueError:
            print("Enter something")
        else:
            break
    with open("student.txt","r") as file:
        var=file.readlines()
        for x in range(len(var)):
            data=var[x].split(",")
            if (data[0] == nam):
                print("------------------------")
                print("Name:",data[0])
                print("Age:",data[1])
                print("Department:",data[2])
                print("------------------------")
                break
        else:
            print("Student not found!!!")
def delete_student():
    while True:
        try:
            nam = input("Enter the name of the student detail to be deleted: ")
            if ( nam=="" ):
                raise ValueError("Enter a name")
        except ValueError:
            print("Enter a name")
        else:
            break
    for x in range(len(student)):
        if (student[x]["name"] == nam):
            student.pop(x)
            print("Student was successfully removed!!!")
            break
    else:
        print("Student not found!!!")
while True:
    result=menu()
    if (result == 1):
        add_student()
    elif (result == 2):
        view_students()
    elif (result == 3):
        search_student()
    elif (result == 4):
        delete_student()
    elif (result == 5):
        print("Exited successfully, Thank you!!!")
        break
    else:
        print("Invalid option!!!")
    
    