grades = {"Aarav":88, "Diya":67, "Rohan":98}
total=0
for score in grades.values():
    total += score
print("Class average:", total / len(grades))
top = max(grades, key = grades.get)
low = min(grades, key = grades.get)
print("top:", top , grades[top])
print("low:", low , grades[low])
input("enter students name:")
score = grades.get(name)

