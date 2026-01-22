student_records = []

def add_student():
    size= int(input("how many students do you want to add?: "))

    for i in range(size):

        name = input (f"\nplease enter the name of student {i+1}:")

        while True:
            id = input (f"\nplease enter the ID of {name} (eg.2021-00009-CM-0): ")
            if len(id) != 15:
                print("\nPlease enter 15 chars only!")
            else:
                for s in student_records:
                    if s["ID"] == id:
                        print(f"\nID:{id} already exist! Please try again")
                        break
                else:
                    break

        program = input(f"\nPlease enter the program of {name} (eg. BSIT): ")

        while True:
            gender = input(f"\nPlease enter the gender of {name} (M or F): ")
            if gender.upper() not in ['M', 'F']:
                print("\nPlease enter M or F only")
            else:
                break

        while True:    
            year = int(input(f"\nPlease enter the year level of {name} (1-4): "))
            if year < 1 or year > 4:
                print("\nPlease enter values from 1-4 only")
            else:
                break

        while True:
            try: 
                midterms_grade = float(input (f"\nplease enter the midterm grade of {name}: "))
                finals_grade = float(input (f"\nplease enter the finals grade of {name}: "))

                if midterms_grade < 0 or finals_grade < 0:
                    print("\nplease enter positive values only")
                else:
                    break
            except ValueError:
                print("\nPlease enter valid values only")

        student_data ={
            "ID":id,
            "Name":name,
            "Midterm": midterms_grade,
            "Finals":finals_grade,
            "Program": program,
            "Gender": gender,
            "Year": year
        }
        print(f"\n{name} added to the records\n")
        student_records.append(student_data)

def display_student(records):

    print("="*10,"Student Records","="*10)
    print(f"\n{'ID':<18}{'Name':<30}{'Program':<8}{'Gender':<7}{'Year Level':<12}{'Midterm':<8}{'Finals':<7}{'Average':<8}{'Remarks'}"
          )

    for student in records:
        average = student.get('Average',0)
        remarks = student.get('Remarks', 'N/A')
        print(f"{student['ID']:<18}{student['Name']:<30}{student['Program']:<8}{student['Gender']:<7}{student['Year']:<12}{student['Midterm']:<8}{student['Finals']:<7}{average:<8}{remarks}")

def calc_student_avg(records):

    for student in records:

        midterm= student["Midterm"]
        finals= student ["Finals"]

        avg = (midterm+finals)/2
        student["Average"] = round(avg,2)

        if avg>=75:
            student["Remarks"] = "PASSED"
        else:
            student["Remarks"] =  "FAILED"

def sort_grades(arr):
    if len(arr) <= 1:
        return arr

    left_arr = arr[:len(arr)//2]
    right_arr = arr[len(arr)//2:]

    left_sorted = sort_grades(left_arr)
    right_sorted = sort_grades(right_arr)

    i = j = 0
    sorted_grades = []

    while i < len(left_sorted) and j < len(right_sorted):

        left_grade = left_sorted[i].get("Average",0)
        right_grade = right_sorted[j].get("Average",0)

        if left_grade >= right_grade:
            sorted_grades.append(left_sorted[i])
            i += 1
        else:
            sorted_grades.append(right_sorted[j])
            j += 1

    while i < len(left_sorted):
        sorted_grades.append(left_sorted[i])
        i += 1

    while j < len(right_sorted):
        sorted_grades.append(right_sorted[j])
        j += 1
        
    return sorted_grades

def sort_name(arr):
    if len(arr) <= 1:
        return arr

    left_arr = arr[:len(arr)//2]
    right_arr = arr[len(arr)//2:]

    left_sorted = sort_name(left_arr)
    right_sorted = sort_name(right_arr)

    i = j = 0
    sorted_name = []

    while i < len(left_sorted) and j < len(right_sorted):

        left_grade = left_sorted[i].get("Name")
        right_grade = right_sorted[j].get("Name")

        if left_grade <= right_grade:
            sorted_name.append(left_sorted[i])
            i += 1
        else:
            sorted_name.append(right_sorted[j])
            j += 1

    while i < len(left_sorted):
        sorted_name.append(left_sorted[i])
        i += 1

    while j < len(right_sorted):
        sorted_name.append(right_sorted[j])
        j += 1
        
    return sorted_name

def sort_ID(arr):
    if len(arr) <= 1:
        return arr

    left_arr = arr[:len(arr)//2]
    right_arr = arr[len(arr)//2:]

    left_sorted = sort_ID(left_arr)
    right_sorted = sort_ID(right_arr)

    i = j = 0
    sorted_id = []

    while i < len(left_sorted) and j < len(right_sorted):

        left_grade = left_sorted[i].get("ID")
        right_grade = right_sorted[j].get("ID")

        if left_grade <= right_grade:
            sorted_id.append(left_sorted[i])
            i += 1
        else:
            sorted_id.append(right_sorted[j])
            j += 1

    while i < len(left_sorted):
        sorted_id.append(left_sorted[i])
        i += 1

    while j < len(right_sorted):
        sorted_id.append(right_sorted[j])
        j += 1
        
    return sorted_id


def search_student(arr):
    target = input("\nPlease enter the ID of the student you want to find: ")
    low = 0
    high = len(arr)-1

    while low <= high:
        mid = (high + low)//2
        mid_ID = arr[mid]["ID"]
        student = arr[mid]

        if mid_ID == target:
            print(f"Student with ID: {target} found!")
            average = student.get('Average',0)
            remarks = student.get('Remarks', 'N/A')
            print(f"\n{'ID':<18} {'Name':<30} {'Program':<8} {'Gender':<7} {'Year Level':<12} {'Midterm':<8} {'Finals':<7} {'Average':<8} {'Remarks'}")
            print(f"{student['ID']:<18} {student['Name']:<30} {student['Program']:<8} {student['Gender']:<7} {student['Year']:<12} {student['Midterm']:<8} {student['Finals']:<7} {average:<8} {remarks}")
            return
        elif mid_ID < target:
            low = mid + 1
        else:
            high = mid - 1
    print(f"\nStudent with ID: {target} is not in the list\n")
            
def delete_student(arr):
    delete = input("\nPlease enter the ID of the student you want to remove: ")
    low = 0
    high = len(arr)-1

    while low <= high:
        mid = (high + low)//2
        mid_ID = arr[mid]["ID"]
        student = arr[mid]

        if mid_ID == delete:
            print(f"\nStudent with ID: {delete} deleted!\n")
            del arr[mid]
            return
        elif mid_ID < delete:
            low = mid + 1
        else:
            high = mid - 1
    print(f"\nStudent with ID: {delete} is not in the list\n")

### MAIN PROGRAM ###

print ("="*10,"WELCOME TO STUDENT RECORD SYSTEM!","="*10)        

while True:
    print("="*5,"main menu","="*5)
    print("1. ADD STUDENT")
    print("2. DISPLAY STUDENT RECORDS")
    print("3. CALCULATE STUDENT AVERAGE AND REMARKS")
    print("4. SEARCH STUDENT")
    print("5. SORT STUDENT BY GRADES (DESCENDING)")
    print("6. SORT STUDENT ALPHABETICALLY (A-Z)")
    print("7. DELETE STUDENT STUDENT")
    print("8. EXIT")

    choice = input("\nPlease enter your choice: ")

    match choice:
        case "1":
            add_student()
        case "2":
            if not student_records:
                print("\nStudent list empty, Please add students first\n")
            else:
                display_student(student_records) 
        case "3":
            if not student_records:
                print("\nStudent list empty, Please add students first\n")
            else:
                print("\nStudent Grades Calculated, Remarks Added!\n")
                calc_student_avg(student_records)
                display_student(student_records)
        case "4":
            if not student_records:
                print("\nStudent list empty, Please add students first\n")
            else:
                student_records = sort_ID(student_records)
                search_student(student_records)
        case "5":
            if not student_records:
                print("\nStudent list empty, Please add students first\n")
            else: 
                student_grade = sort_grades(student_records)
                display_student(student_grade)
        case "6":
            if not student_records:
                print("\nStudent list empty, Please add students first\n")
            else:
                student_names = sort_name(student_records)
                display_student(student_names)
        case "7":
            if not student_records:
                print("Student list empty, Please add students first")
            else:
                student_records = sort_ID(student_records)
                delete_student(student_records)
                display_student(student_records)
        case "8":
            print("Thank you for using the Student Record System")
            break
        case _:
            print("Invalid input, Please enter values from 1-8 only")
            input("Press Enter to continue...")