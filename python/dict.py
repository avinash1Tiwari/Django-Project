student = {
    "name": "Avinash",
    "age": 25,
    "city": "Delhi"
}

student["cc"] = "ram"

for key in student:
    print(key , " : ", student[key])


for value in student.values():
    print(value, end = ",")



