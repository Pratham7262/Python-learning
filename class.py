"""Beginner-friendly OOP concepts in one file.

Concepts covered:
1) Class
2) Object
3) Constructor
4) super() constructor
5) Encapsulation
6) Inheritance
7) Polymorphism
8) Abstraction
"""

from abc import ABC, abstractmethod


# 1) Class + 2) Object + 3) Constructor
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(f"Student: {self.name}, Marks: {self.marks}")


# 4) super() constructor + 6) Inheritance
class Person:
    def __init__(self, name):
        self.name = name
        print("Person constructor called")


class Employee(Person): 
    def __init__(self, name, salary):
        super().__init__(name)  # Calls parent constructor
        self.salary = salary
        print("Employee constructor called")

    def show(self):
        print(f"Employee: {self.name}, Salary: {self.salary}")


# 5) Encapsulation (using private attribute)
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private variable

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


# 7) Polymorphism (same method name, different behavior)
class Dog:
    def sound(self):
        print("Dog says: Woof")


class Cat:
    def sound(self):
        print("Cat says: Meow")


def animal_sound(animal):
    # dog().sound()
    animal.sound()


# 8) Abstraction (abstract class)
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


def main():
    print("\n1) CLASS, OBJECT, CONSTRUCTOR")
    s1 = Student("Aman", 89)  # Object of Student
    s1.show()

    print("\n2) INHERITANCE + SUPER CONSTRUCTOR")
    e1 = Employee("Riya", 50000)
    e1.show()

    print("\n3) ENCAPSULATION")
    acc = BankAccount("Neha", 1000)
    acc.deposit(500)
    print("Balance (via method):", acc.get_balance())

    print("\n4) POLYMORPHISM")
    animal_sound(Dog())
    animal_sound(Cat())

    print("\n5) ABSTRACTION")
    rect = Rectangle(10, 4)
    print("Rectangle area:", rect.area())


if __name__ == "__main__":
    main()
