"""Simple school Traversal System """

#sample school data structure
school = {
    "name": "Nampa High School",
    "classes": {
        "Grade 10": {
            "students": [
                {"name": "Alice", "age": 15, "subjects": ["Math", "Science", "English"]},
                {"name": "Ssebuguzi",  "age": 29, "subjects": ["Physics", "Chemistry", "Mathematics"]},
                {"name": "Collin", "age": 121, "subjects":["SST", "Luganda", "Literature"]}
            ],
            
            "teacher": "Mr.Thompson"
        },
        
        "Grade 11": {
            "students": [
                {"name": "Charlie", "Age": 23, "subjects": ["Mathematics", "Chem", "ICT"]},
                {"name": "Sebastian", "Age": 34, "subjects": ["Biology", "Literature", "Othopaedics"]}
            ],
             "teacher": "Mr.Wilson"
        },
        
        "Grade 12": {
            "students": [
                {"name": "Ainebyona", "Age": 65, "subjects": ["Geography", "Princples of Electroniics", "ICT"]},
                {"name": "Wamukota", "Age": 45, "subjects": ["Uganda", "Kenya", "Tanzania Literature"]},
                {"name": "Wabwire", "Age": 23, "subjects": ["Physics", "Econ", "Biology"]} 
            ],
            "teacher": "Mr.Wilson"
        }
       
    }
}

def display_school_info():
    """Display basic school information"""
    print(f"🏫 Welcome to {school['name']}!")
    print("=" * 40)
    
def list_all_classes():
    """List all classes in the school"""
    print("\n 🏛 CLASSES IN THE SCHOOL")
    
    for class_name in school["classes"]:
        print(f" - {class_name}")
        
def show_class_details(class_name):
    """Show details for the class"""
    if class_name in school["classes"]:
        class_info = school["classes"][class_name]
        print(f"\n 👩‍🎓 {class_name} - Teacher: {class_info['teacher']}")
        print("Students:")
        for student in class_info["students"]:
            print(f" . {student['name']} (Age: {student['age']})")
            print(f"    Subjects: {', '.join(student['subjects'])}")
            
    else:
        print(f"Class  '{class_name}' not found!")
        
def find_student(student_name):
    """Find a student by name across all classes"""
    print(f"\n 🔎 Searching for student: {student_name}")
    found= False
    
    for class_name, class_info in school["classes"].items():
        for student in class_info["students"]:
            if student["name"].lower() == student_name.lower():
                print(f"Found in {class_name}!")
                print(f"   Age: {student['age']}")
                print(f"   Subjects: {', '.join(student['subjects'])}")
                found = True
                break
            
    if not found:
        print("Student not  found in any class!")
        
def count_students_per_class():
    """Count how many students are in class"""
    print("📈 STUDENT COUNT PER CLASS:")
    for class_name, class_info in school["classes"].items():
        student_count = len(class_info["students"])
        print(f" {class_name}: {student_count} students")
        

def students_taking_subject(subject_name):
    """Find all students taking a specific subject"""
    print(f"\n 📈 Students taking {subject_name}: ")
    found_any = False
    
    for class_name, class_info in school["classes"].items():
        for student in class_info["students"]:
            if subject_name.title() in student["subjects"]:
                print(f"   .{student['name']}   ({class_name})")
                found_any = True
                
    if not found_any:
        print(f"No students found taking {subject_name}")
        
#simple menu system
def main():
    """Main program with simple menu"""
    display_school_info()
    
    while True:
        print("\n " + "="* 40)
        print("SCHOOL DATA TRAVERSAL MENU")
        print("=" * 40)
        print("1. List all Classes")
        print("2. Show class details")
        print("3. Find student")
        print("4. Count students per class")
        print(f"5. Find students per subject")
        print("6.Exit")
        
        
        choice = input("\n Enter your choice (1-6): ").strip()
        
        if choice == '1':
            list_all_classes()
        elif choice == '2':
            class_name = input("Enter class name (e.g...Grade 10): ").strip()
            show_class_details(class_name)
        
        elif choice == '3':
            student_name = input("Enter student name: ").strip()
            find_student(student_name)
            
        elif choice == '4':
            count_students_per_class()
        
        elif choice == '5':
            subject = input("Enter subject name: ").strip()
            students_taking_subject(subject)
            
        elif choice == '6':
            print("✋ Thank you for using School Data Traversal!")
            break
        else:
            print("❌ Invalid choice! Please enter 1 -6")
            
#run the program
if __name__ == "__main__":
    main()
    
    