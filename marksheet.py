def Mathematics(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "F"

def Science(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "F"

def English(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "F"

def Computer(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "F"

def Geography(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "F"



print("****Welcome to the Marksheet Generator****")


name=input("Please enter the student's name: ")
roll_number=input("Please enter the student's roll number: ")       
subjects=["Mathematics", "Science", "English", "Computer", "Geography"]
marks={}    
for subject in subjects:
    mark=int(input(f"Please enter marks for {subject}: "))
    marks[subject]=mark 
total_marks=sum(marks.values())
percentage=(total_marks/500)*100
print("\nMarksheet")
print(f"Name: {name}")
print(f"Roll Number: {roll_number}")
print("Subjects and Marks:")

print(f"Mathematics: {marks['Mathematics']} - {Mathematics(marks['Mathematics'])} \nScience: {marks['Science']} - {Science(marks['Science'])} \nEnglish: {marks['English']} - {English(marks['English'])} \nComputer: {marks['Computer']} - {Computer(marks['Computer'])} \nGeography: {marks['Geography']} - {Geography(marks['Geography'])}")

print(f"\nTotal Marks: {total_marks}/500")



if percentage >= 90:
    print("Grade: A")
elif percentage >= 80:
    print("Grade: B")
elif percentage >= 65:
    print("Grade: C")
elif percentage >= 50:
    print("Grade: D")
else:
    print("Fail")



      
