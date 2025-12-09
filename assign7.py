wages = {
    "Aanchal": 200,
    "Rohan": 180,
    "Sanya": 250
}

hours_worked = [
    ("Aanchal", 160),
    ("Rohan", 150),
    ("Sanya", 170)
]

for name, hours in hours_worked:
    salary = wages[name] * hours
    print(name, "earned ₹", salary, "this month")
