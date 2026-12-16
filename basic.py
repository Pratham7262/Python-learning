def variables_and_operators_demo():
	# Basic variables
	a = 10
	b = 3
	name = "Student"

	print("Name:", name)
	print("a =", a, ", b =", b)

	# Arithmetic operators
	print("a + b =", a + b)
	print("a - b =", a - b)
	print("a * b =", a * b)
	print("a / b =", a / b)
	print("a % b =", a % b)
	print("a ** b =", a ** b)

	# Comparison operators
	print("a > b:", a > b)
	print("a == b:", a == b)
	print("a != b:", a != b)

	# Logical operators
	is_big = a > 5
	is_small = b < 5
	print("is_big and is_small:", is_big and is_small)
	print("is_big or False:", is_big or False)
	print("not is_small:", not is_small)


# variables_and_operators_demo()


def increment_decrement_demo():
	count = 5
	print("Start value:", count)

	# Increment (Python does not use ++)
	count += 1
	print("After increment (+1):", count)

	# Decrement (Python does not use --)
	count -= 1
	print("After decrement (-1):", count)

	# Multiple steps
	count += 3
	print("After adding 3:", count)

	count -= 2
	print("After subtracting 2:", count)


# increment_decrement_demo()


def for_loop_demo():
	print("For loop with range(5):")
	for i in range(5):
		print("i =", i)

	print("\nFor loop with range(1, 6):")
	for num in range(2, 6):
		print("num =", num)

	print("\nFor loop through a list:")
	fruits = ["apple", "banana", "mango"]
	for fruit in fruits:
		print("fruit =", fruit)


# for_loop_demo()


def array_and_string_demo():
	# In Python, we usually use a list as a basic array.
	numbers = [10, 20, 30, 40]
	print("Array (list):", numbers)
	print("First element:", numbers[0])
	print("Length of array:", len(numbers))

	# String is text data.
	text = "Hello Python"
	print("String:", text)
	print("First character:", text[0])
	print("Uppercase:", text.upper())
	print("Length of string:", len(text))
	text1 = ''
	text2 = ''
	# Reverse the string manually using a for loop
	for i in range(len(text) - 1, -1, -1):
		text1 += text[i]
	# Reverse the string using slicing
	text2 = text[::-1]
	print("Reversed string (manual):", text1)
	print("Reversed string (slicing):", text2)


array_and_string_demo()


def reverse_for_loop_demo():
	print("\nReverse for loop with range:")
	for i in range(5, 0, -1):
		print("i =", i)

	print("\nReverse for loop through a list:")
	fruits = ["apple", "banana", "mango"]
	for fruit in reversed(fruits):
		print("fruit =", fruit)


# reverse_for_loop_demo()
