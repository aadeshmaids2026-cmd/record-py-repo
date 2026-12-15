students={}
def add_student():
    roll=input("Enter Roll No:")
    name=input("Enter name :")
    dept=input("Enter Department:")
    students[roll]={"Name":name,"department":dept}
    print("student added successfully")
def view_students():
    if not students:
        print("no students records found")
        return
    print("\n---students records---")
    for roll,data in students.items():
        print("roll no:",roll,"|name:",data["department"])
def search_student():
    roll=input("enter roll no to search:")
    if roll in students:
        print(students[roll])
    else:
        print("students not found")
def delete_students():
    roll=input("enter roll no to serach:")
    if roll in students:
        print(students[roll])
    else:
        print("student not found")
while True:
  print("\n1. Add Student")
  print("2. View Students")
  print("3. Search Student")
  print("4. Delete Student")
  print("5. Exit")
  choice = input("Enter your choice: ")
  if choice == "1":
    add_student()
  elif choice == "2":
    view_students()
  elif choice == "3":
    search_student()
  elif choice == "4":
     delete_students()
  elif choice == "5":
    print("Exiting...")
    break
  else:
    print("Invalid choice.")1