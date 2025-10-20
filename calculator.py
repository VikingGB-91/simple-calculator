def add(a,b):
	return a + b
def subtract(a,b):
	return a - b
def multiply(a,b):
	return a * b
def divide(a,b):
	if b == 0:
		return "Cannot divide by zero!"
	return a / b

while True:
	print("\nSimple Calculator")
	print("1. Add")
	print("2. Subtract")
	print("3. Multiply")
	print("4. Divide")
	print("0. Exit")

	choice = input("Choose an option")

	if choice == "0":
		print("Goodbye!")
		break

	if choice in ("1", "2", "3", "4"):
		try:
			num1 = float(input("Enter first number: "))
			num2 = float(input("Enter second number: "))
		except ValueError:
			print(" Invalid input, please enter numbers only.")
			continue

		if choice == "1":
			result = add(num1, num2)
		elif choice == "2":
			result = subtract(num1, num2)
		elif choice == "3":
			result = multiply(num1, num2)
		elif choice == "4":
			result = divide(num1, num2)

		print(f"Result: {result}")
	else:
		Print("Invalid choice, please select 0-4.")
