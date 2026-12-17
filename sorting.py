"""
Sorting in Python
=================

Run this file to see several common ways to sort data.

Sorting means arranging values in an order:
    ascending:  1, 2, 3, 4
    descending: 4, 3, 2, 1
"""


def built_in_sort_demo():
    numbers = [5, 2, 9, 1, 5, 6]

    # sorted() returns a new list and keeps the original unchanged.
    ascending = sorted(numbers)
    descending = sorted(numbers, reverse=True)

    print("Original list:", numbers)
    print("sorted() ascending:", ascending)
    print("sorted() descending:", descending)

    # list.sort() changes the original list and returns None.
    numbers.sort()
    print("list.sort() result:", numbers)


def sorting_strings_and_objects_demo():
    names = ["Ravi", "Aman", "Zoya", "neha"]
    print("\nStrings (case-insensitive):", sorted(names, key=str.lower))

    students = [
        {"name": "Aman", "marks": 82},
        {"name": "Zoya", "marks": 95},
        {"name": "Ravi", "marks": 74},
    ]

    by_marks = sorted(students, key=lambda student: student["marks"])
    by_highest_marks = sorted(
        students, key=lambda student: student["marks"], reverse=True
    )
    print("Students by marks:", by_marks)
    print("Students by highest marks:", by_highest_marks)


def bubble_sort(numbers):
    """Repeatedly swap neighboring values that are in the wrong order."""
    result = numbers.copy()
    #[1,3,2,11,1]
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def selection_sort(numbers):
    """Find the smallest remaining value and place it next."""
    result = numbers.copy()

    for start in range(len(result)):
        smallest = start
        for index in range(start + 1, len(result)):
            if result[index] < result[smallest]:
                smallest = index
        result[start], result[smallest] = result[smallest], result[start]
    return result


def insertion_sort(numbers):
    """Insert each value into its correct position in the sorted part."""
    result = numbers.copy()

    for index in range(1, len(result)):
        value = result[index]
        position = index - 1
        while position >= 0 and result[position] > value:
            result[position + 1] = result[position]
            position -= 1
        result[position + 1] = value
    return result


def merge_sort(numbers):
    """Split the list, sort each half, and merge the sorted halves."""
    if len(numbers) <= 1:
        return numbers.copy()

    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])
    merged = []
    left_index = right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    return merged + left[left_index:] + right[right_index:]


def quick_sort(numbers):
    """Choose a pivot and recursively sort values on both sides."""
    if len(numbers) <= 1:
        return numbers.copy()

    pivot = numbers[-1]
    smaller = [number for number in numbers[:-1] if number <= pivot]
    larger = [number for number in numbers[:-1] if number > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(larger)


def manual_sort_demo():
    # These algorithms do not call sorted() or list.sort().
    numbers = [7, 3, 9, 1, 4, 3]
    algorithms = {
        "Bubble sort": bubble_sort,
        "Selection sort": selection_sort,
        "Insertion sort": insertion_sort,
        "Merge sort": merge_sort,
        "Quick sort": quick_sort,
    }

    print("\nManual sorting algorithms:")
    for name, algorithm in algorithms.items():
        print(f"{name}: {algorithm(numbers)}")


def no_builtin_sort_example():
    """Sort in both directions using only loops and comparisons."""
    numbers = [6, 2, 8, 1, 5]
    ascending = numbers.copy()
    descending = numbers.copy()

    # Move the smallest value to the front on every pass.
    for start in range(len(ascending)):
        for index in range(start + 1, len(ascending)):
            if ascending[start] > ascending[index]:
                ascending[start], ascending[index] = (
                    ascending[index],
                    ascending[start],
                )

    # Move the largest value to the front on every pass.
    for start in range(len(descending)):
        for index in range(start + 1, len(descending)):
            if descending[start] < descending[index]:
                descending[start], descending[index] = (
                    descending[index],
                    descending[start],
                )

    print("\nSorting without sorted() or sort():")
    print("Original:", numbers)
    print("Ascending:", ascending)
    print("Descending:", descending)


def main():
    built_in_sort_demo()
    sorting_strings_and_objects_demo()
    manual_sort_demo()
    no_builtin_sort_example()


main()
