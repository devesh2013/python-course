
subjects = ("Math", "Science", "English")
students = {"Alice", "Bob"}
grade_book = {
    "Alice": [90, 85, 92],
    "Bob": [78, 82, 80]
}

name = input("Enter student name: ")
if name not in students:
    students.add(name)
    grades = [int(input(f"{sub} score: ")) for sub in subjects]
    grade_book[name] = grades
print("\n--- Grade Book ---")
for student, scores in grade_book.items():
    avg = sum(scores) / len(scores)
    print(f"{student}: {scores} | Average: {avg:.1f}")