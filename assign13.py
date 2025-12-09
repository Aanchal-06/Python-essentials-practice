def calculate_calories(carbs, fats, proteins):
    return (carbs * 4) + (fats * 9) + (proteins * 4)

carbs = float(input("Enter grams of carbohydrates: "))
fats = float(input("Enter grams of fats: "))
proteins = float(input("Enter grams of proteins: "))

total_calories = calculate_calories(carbs, fats, proteins)

print(f"\nTotal daily caloric intake: {total_calories} calories")
