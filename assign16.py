num = input("Enter a number: ")

if num.isdigit():
    num = int(num)
    factorial = 1
    
    for i in range(1, num + 1):
        factorial *= i

    print("Factorial:", factorial)
else:
    print("Error: Please enter an integer number.")
