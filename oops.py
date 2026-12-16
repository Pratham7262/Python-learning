"""Basic OOP (Object-Oriented Programming) example in Python."""


class Student:
	def __init__(self, name, age):
		self.name = name
		self.age = age

	def introduce(self):
		print("My name is", self.name, "and I am", self.age, "years old.")


def oops_basic_demo():
	# Create objects from the class
	student1 = Student("Rahul", 20)
	student2 = Student("Anita", 22)

	# Call object methods
	student1.introduce()
	student2.introduce()


oops_basic_demo()
