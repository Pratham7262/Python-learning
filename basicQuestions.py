"""Beginner practice: String and Array questions with logic and answers.

Each section has:
1) Question
2) Logic (how to think)
3) Answer (Python code)
"""


def string_q1_reverse_string():
	"""
	Q1: Reverse a string.
	Example: "python" -> "nohtyp"

	Logic:
	- Strings support slicing.
	- text[::-1] means start to end with step -1 (reverse order).
	"""
	text = "python"
	answer = text[::-1]
	print("String Q1")
	print("Input:", text)
	print("Answer:", answer)
	print()


def string_q2_count_vowels():
	"""
	Q2: Count vowels in a string.
	Example: "education" -> 5

	Logic:
	- Loop through each character.
	- If character is in "aeiou", increase count.
	"""
	text = "education"
	vowels = "aeiou"
	count = 0

	for ch in text.lower():
		if ch in vowels:
			count += 1

	print("String Q2")
	print("Input:", text)
	print("Answer:", count)
	print()


def string_q3_palindrome_check():
	"""
	Q3: Check if a string is palindrome.
	A palindrome reads the same forward and backward.
	Example: "madam" -> True

	Logic:
	- Compare the string with its reversed form.
	- If both are equal, it is palindrome.
	"""
	text = "madam"
	is_palindrome = text == text[::-1]

	print("String Q3")
	print("Input:", text)
	print("Answer:", is_palindrome)
	print()


def string_q4_reverse_keep_case_and_spaces():
	"""
	Q4: Reverse a string but keep space positions and original case pattern.
	Example: "Ab cDe F" -> "Fe dCb A"
	Example: "My name is Chirag Singh" -> "hgniS garihC si eman yM"
	Example: "my name is chirag singh" -> "ym eman si garihc hgnis"
	array = ["my", "name", "is", "chirag", "singh"]
	Example: "my name is chirag singh" -> "hg nisg ar ihcsie manym"

	Logic:
	- Take only non-space characters and reverse them.
	- Walk through original string index by index.
	- If current character is a space, keep a space.
	- Otherwise, take next reversed character and convert its case to match
	  the original position's case (upper/lower).
	"""
	text = "Ab cDe F"

	letters = [ch for ch in text if ch != " "]
	letters.reverse()

	result = []
	letter_index = 0

	for original_ch in text:
		if original_ch == " ":
			result.append(" ")
			continue

		new_ch = letters[letter_index]
		letter_index += 1

		if original_ch.isupper():
			result.append(new_ch.upper())
		elif original_ch.islower():
			result.append(new_ch.lower())
		else:
			result.append(new_ch)

	answer = "".join(result)

	print("String Q4")
	print("Input:", text)
	print("Answer:", answer)
	print()


def array_q1_find_max():
	"""
	Q1: Find the largest number in an array (list).
	Example: [3, 10, 2, 8] -> 10

	Logic:
	- Start max_value as first element.
	- Compare each element and update max_value when bigger value appears.
	"""
	arr = [3, 10, 2, 8]
	max_value = arr[0]

	for num in arr:
		if num > max_value:
			max_value = num

	print("Array Q1")
	print("Input:", arr)
	print("Answer:", max_value)
	print()


def array_q2_sum_of_elements():
	"""
	Q2: Find sum of all array elements.
	Example: [1, 2, 3, 4] -> 10

	Logic:
	- Keep a running total.
	- Add each element one by one.
	"""
	arr = [1, 2, 3, 4]
	total = 0

	for num in arr:
		total += num

	print("Array Q2")
	print("Input:", arr)
	print("Answer:", total)
	print()


def array_q3_remove_duplicates():
	"""
	Q3: Remove duplicates from array while keeping order.
	Example: [1, 2, 2, 3, 1, 4] -> [1, 2, 3, 4]

	Logic:
	- Create empty list unique.
	- For each item, add it only if it is not already in unique.
	"""
	arr = [1, 2, 2, 3, 1, 4]
	unique = []

	for item in arr:
		if item not in unique:
			unique.append(item)

	print("Array Q3")
	print("Input:", arr)
	print("Answer:", unique)
	print()


def run_all_questions():
	print("=== STRING QUESTIONS ===")
	string_q1_reverse_string()
	string_q2_count_vowels()
	string_q3_palindrome_check()
	string_q4_reverse_keep_case_and_spaces()

	print("=== ARRAY QUESTIONS ===")
	array_q1_find_max()
	array_q2_sum_of_elements()
	array_q3_remove_duplicates()


if __name__ == "__main__":
	run_all_questions()
