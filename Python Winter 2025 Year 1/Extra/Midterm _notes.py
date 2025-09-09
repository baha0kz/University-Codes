
# Week 1
# Object-Oriented Programming

# Two common paradigms:
# - Procedural Programming: Focuses on functions and sequences of instructions
# - Object-Oriented Programming: Focuses on objects and their interactions (Python, Java)

# Advantages of OOP:
# - Modularity: Code is divided into independent parts
# - Reusability: Objects and classes can be reused across programs
# - Scalability: Easier to manage larger codebases
# - Flexibility: Easy to update or extend functionally

# Class: Blueprint for creating objects
# Object: An instance of a class
# Attributes: Characteristics of an object (variables)
# Methods: Actions or behaviours of an object (functions)

# PascalCase - capitalizes the first letter of each word

class Classname:
    def __init__(self, attribute1, attribute2):
        self.attribute1 = attribute1
        self.attribute2 = attribute2

    def method_name(self):
        # Actions
        pass # Passes on the function and will go to this later


class Car:
    def __init__(self, make, model, colour):
        self.make = make
        self.model = model
        self.colour = colour

    def start(self):
        print(f"The {self.colour} {self.make} {self.model} is starting.")

    def drive(self):
        print(f"The {self.colour} {self.make} {self.model} is starting.")

your_car = Car("Toyota", "Camry", "blue")

your_car.start()
your_car.drive()

# Exercise 1

# Task 1
# Creating a class "Book" with attributes
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # Creating methods "read" and "details"
    def read(self):
        print(f"The book you're reading is {self.title} by {self.author} ")

    def details(self):
        print(f"Title: {self.title}, Author: {self.author}")

# Creating objects for the title and the author of the book
your_book = Book("To Kill a Mockingbird", "Harper Lee")

# Calling out the methods
your_book.read()
your_book.details()

# Task 2
# Creating a subclass "Ebook" with attributes
class Ebook(Book):
    def __init__(self, title, author, file_size):
        # The super function calls a parent class's method to reuse its functionality
        super().__init__(title, author)
        self.file_size = file_size

    # Creating a method called "download"
    def download(self):
        print(f"Downloading {self.title} ... File size: {self.file_size}MB")

# Creating objects for the Ebook title, authors, and file size
your_ebook = Ebook("Harry Potter and the Sorcerer's Stone", "J.K. Rowling", 6)

# Call out the method
your_ebook.download()

# Exercise 2

# Setting a class with attributes
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

# Adding a method "bark" and a string with the output
    def bark(self):
        print(f"{self.name} says woof!")

# Creating the objects for the name and breed of the dog
your_dog = Dog("Duke", "Golden Retriever")

# Calling the method
your_dog.bark()

# Exercise 3

# Setting a class called "calculator"
class Calculator:
    # Creating a method called "Add" and "Subtract"
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

# Creating an object called Calculator to add and subtract values
result = Calculator()

# Calling out the methods
print(result.add(5, 3))
print(result.subtract(5,3))

# Exercise 4

# Creating a class called "Vehicle" with attributes
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

# Creating a subclass called Car and adding another attribute
class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats

# Creating an object that assigns the values
car1 = Car("Toyota", "Corolla", 5)

# Printing out the attributes
print(f"{car1.brand} {car1.model} {car1.seats}")

# OOP Week 2: Methods and Attributes
# Attributes are variables that belong to a class or an object
# - They can also store data relevant to the object or class
# 2 types of attributes, Instance attributes and Class attributes

# Class methods use "@classmethod" and operate on class attributes
# Static methods use "@staticmethod" and don't access instance or class-specific data

# Use Static Methods When:
# - The method doesn't need to interact with the class or any instance
# - Method is a utility function that belongs to the class
# - Ex. A "convert_to_celsius" method inside a Temperature class

# Use Class Methods when:
# - You need to modify class-level attributes or create objects dynamically
# - The behaviour of a method should change based on the calling class
# - Ex. A create method in a base class that dynamically creates instances of a subclass

# Decorators are functions in Python that modify the behaviour of other functions or methods
# Ex. @decorator_name is equivalent to decorator_name(function)
# Using @staticmethod and @classmethod helps distinguish methods in Python
# - Regualr instance methods (self methods)
# - Class-level methods (cls methods)
# - Methods that don't need access to instance or class attributes (static methods)

# Instance Attributes
# - Is defined inside the __init__ method

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

dog1 = Dog("Buddy", 3)
print(dog1.name, dog1.age)

# Class Attributes
# - Shared across all instances and is defined in the class body

class Car:
    wheels = 4

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

car1 = Car("Toyota", "Corolla")
car2 = Car("Honda", "Civic")

print(car1.wheels, car1.brand, car1.model)
print(car2.wheels, car2.brand, car2.model)
Car.wheels = 5
print(car1.wheels, car2.wheels)

# Static Methods
# For methods that don't access or modify class/instance attributes

class Example:
    @staticmethod
    def method():
        return "Static Method"

print(Example.method())

class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b

print(MathUtils.add(3, 5))
print(MathUtils.multiply(4, 7))

# Attribute Access and Modifications
# Python Built-in Functions

# getattr(obj, "attr", default)
# Retrives the value of an object's named attribute, or a default if it doesn't exist
class Person:
    def __init__(self, name):
        self.name = name

p1 = Person("Alice")
print(getattr(p1, "name"))
print(getattr(p1, "age", "N/A"))

# setattr(obj, "attr", value)
# Sets the value of the named attribute of an object
class Person1:
    pass

p2 = Person1()
setattr(p2, "age", 30)
print(p2.age)

# hasattr(obj, "attr")
# Checks if an object has the named attribute, returning True if it does and False otherwise
class Person2:
    def __init__(self, name):
        self.name = name

p3 = Person2("Peter")
print(hasattr(p3, "name"))
print(hasattr(p3, "age"))

# delattr(obj, "attr")
# Deletes the named attribute from an object
class Person3:
    def __init__(self, name):
        self.name = name

p4 = Person3("Joe")
delattr(p4, "name")
print(hasattr(p4, "name")) # Output should be False

# self and Instance Scope
# self represents the current instance of the class
# - is used to access instance attributes and methods

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return (f"Name: {self.name}, Age: {self.age}")

dog1 = Dog(name = "Buddy", age = 3)
print(dog1.info())

class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def info(cls):
        return f"This is {cls.__name__}"

print(MathUtils.info())
print(MathUtils.add(3, 5))

class Car:
    wheels = 4
    def __init__(self, colour):
        self.colour = colour

car = Car("Red")
print(getattr(car, "colour")) # Red
setattr(car, "colour", "Blue")
print(hasattr(car, "colour")) # True
delattr(car, "colour")

# Exercise A:

class MathOperations:
    operation_count = 0

    def add(a, b):
        MathOperations.operation_count += 1
        return a + b

    @classmethod
    def get_operation_count(cls):
        return cls.operation_count

    @staticmethod
    def is_even(number):
            return (number % 2 == 0)

operations = MathOperations
sum = operations.add(2, 4)
sum1 = operations.add(3, 8)

number = MathOperations.is_even(5)

print(f"Results: {sum}, {sum1}")
print(f"Is 5 an even number? {'Yes' if number else 'No'}")
print(f"Total number of operations: {MathOperations.get_operation_count()}")

# Exercise B:

class BankAccount:
    _bank_name = "Python Bank"

    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if self.is_valid_amount(amount):
            self.balance += amount
            print(f"${amount} deposited. New balance: ${self.balance}.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if not self.is_valid_amount(amount):
            print("Invalid withdrawal amount.")
        elif amount > self.balance:
            print(f"Insufficient funds. Current balance: ${self.balance}.")
        else:
            self.balance -= amount
            print(f"${amount} withdrawn. New balance: ${self.balance}.")

    @classmethod
    def bank_name(cls):
        return cls._bank_name

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0

# Program to demonstrate the BankAccount class
def account():
    alice_account = BankAccount("Alice", 500)

    alice_account.deposit(200)
    alice_account.withdraw(100)

    alice_account.withdraw(700)

    print(f"Account Holder: {alice_account.account_holder}")
    print(f"Account Balance: ${alice_account.balance}")
    print(f"Bank Name: {BankAccount.bank_name()}")

account()

# Week 3 OOP: Encapsulation & Data Hiding, Special Methods

# Encapsulation is bundling attributes and methods into a single class
# Main principle of OOP
# Encapsulation does the following:
# Protects data, Promotes modularity and reuse of codes, Hides details, allows controlled access

# Access modifiers in python:
# - Public which is accessible from anywhere
# - Protected which is indicated by a single underscore (_attribute)
# - Private which is indicated by double underscores (__attribute)

# Access private attributes with Name Mangling
# Name Mangling: Renames private attributes (__attribute) to _ClassName_attribute internally
# - This prevents direct access to private attributes outside the class
# - Not a security feature but a convention to promote encapsulation

# When to use name mangling?
# - To protect sensitive data (e.g., __balance or encryption keys) from direct modification
# - Prevent subclasses from accidentally overwriting parent class attributes

# Getters: Access private/protected attributes
# Setters: Update private/protected attributes with validation

# Special Methods
# Predefined methods that are identified by double underscores (__) at the start and end of names
# Ex. Commonly used special methods: __init__, __str__, __add__, __repr__

# Aritmetic special methods:
# __add__, __sub__, __mul__, __truediv__

# Customize behavior for comparisons operates:
# __eq__: Equality (==)
# __it__: Less than (<)
# __le__: Less than or equal (<=)
# __gt__: Greater than (>)
# __ge__: Greater than or equal (>=)

# Public Attributes
class Car:
    def __init__(self):
        self.colour = "red"

car = Car()
print(car.colour) # Gives output "red"
car.colour = "blue"
print(car.colour) # Gives output "blue"

# Protected Attributes
class Car:
    def __init__(self, speed = 100):
        self._speed = speed

car = Car(200)
print(car._speed) # Works but discouraged

# Private Attributes
class BankAccount:
    def __init__(self):
        self.__balance = 1000

account1 = BankAccount()
# print(account.__balance) # Raises an Attribute Error
print(account1._BankAccount__balance) # Using Name Mangling

# Getters and Setters

class BankAccount:
    def __init__(self):
        self.__balance = 1000

    def get_balance(self):
        return self.__balance

    def set_balance(self, value):
        if value > 0:
            self.__balance = value

account = BankAccount()
print(account.get_balance())

account.set_balance(500)
print(account.get_balance())

# __init__: Object initialization
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# __str__: String representation
def __str__(self):
    return (f"{self.name}, {self.age} years old")

# User_friendly string representation of an object
# generate readable and human-friendly rep of an object
# - print(obj) is executed
# - str(obj) is called explicitly

# __repr__: Official string representation
def __repr__(self):
    return (f"Person('self.name', {self.age})")

# Developer-friendly: for developers
# generates an unambiguous and developer-friendly rep of an object
# - repr(obj) is called explicitly

# __init__: Object initialization
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# __str__: String representation
def __str__(self):
    return (f"{self.name}, {self.age} years old")

# User_friendly string representation of an object
# generate readable and human-friendly rep of an object
# - print(obj) is executed
# - str(obj) is called explicitly

# __repr__: Official string representation
def __repr__(self):
    return (f"Person('self.name', {self.age})")

# Developer-friendly: for developers
# generates an unambiguous and developer-friendly rep of an object
# - repr(obj) is called explicitly

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    def __str__(self):
        return f"{self.title} by {self.author}"

# Developer friendly
    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r})"

book = Book("1984", "George Orwel")
print(book)
print(str(book))
print(repr(book))

# if __str__ is not defined:
# Python falls back to __repr__ for str() and print()
# if __repr__ is not defined:
# Python uses a default implementation inherited from an object
# - shows the type and memory address

class Vector:
    def __init__(self, x, y):
        self.x =x
        self.y = y

    def __add__(self, other):
       return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)

# Exercise A
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.__is_checked_out = False

    def check_out(self):
        if self.__is_checked_out:
            print("Book is already checked out!")
        else:
            self.__is_checked_out = True
            print("Checking out the book...")

    def check_in(self):
        if not self.__is_checked_out:
            print("Book is already available!")
        else:
            self.__is_checked_out = False
            print("Checking in the book...")

    def get_status(self):
        return "Checked Out" if self.__is_checked_out else "Available"


# Testing the Book class
book = Book("1984", "George Orwell")

print(f"Title: {book.title}, Author: {book.author}")
print(f"Status: {book.get_status()}")

book.check_out()
print(f"Status: {book.get_status()}")

book.check_in()
print(f"Status: {book.get_status()}")

book.check_in()  # Attempt to check in an already available book

# Exercise B

class BankAccount:
    def __init__(self):
        self.__balance = 0

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Depositing {amount}...")
            print(f"New Balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.__balance:
            print(f"Attempting to withdraw {amount}...")
            print("Insufficient funds!")
        elif amount > 0:
            self.__balance -= amount
            print(f"Withdrawing {amount}...")
            print(f"New Balance: {self.__balance}")
        else:
            print("Withdrawal amount must be positive.")

# Testing the BankAccount class
account = BankAccount()

print(f"Initial Balance: {account.get_balance()}")

account.deposit(500)
account.withdraw(200)
account.withdraw(400)

print(f"Final Balance: {account.get_balance()}")

# Exercise C

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __eq__(self, other):
        if isinstance(other, Book):
            return self.title == other.title and self.author == other.author
        return False

# Testing the Book class
book1 = Book("1984", "George Orwell")
book2 = Book("Animal Farm", "George Orwell")

print(book1)
print(book2)

print("Are the books the same?", book1 == book2)

print("Creating two identical books...")
identical_book1 = Book("1984", "George Orwell")
identical_book2 = Book("1984", "George Orwell")
print(identical_book1)
print("Are the identical books the same?", identical_book1 == identical_book2)

# Week 4 OOP: Class Hierarchies and Inheritance
# Inheritance: A technique in OOP that allows a new (child) class to be created based on an existing (parent) class

# Purpose:
# - Organizes class hierarchies based on commonalities.
# - Reduces code duplication and enhances code reuse.
# - Enables extension and modification of existing class functionality.

# Benefits of Inheritance
# - Code Reusability: A child class inherits attributes and methods from its parent class.
# - Extensibility: Child classes can extend or modify the inherited functionality.
# - Better Organization: Promotes structured and hierarchical software design.
# - Object Interaction: Enables objects of different classes to communicate effectively.

# Class Diagrams & Hierarchies
# Class Diagram: A visual representation of relationships among classes
# Example:
# - Person (Base Class) --> Inherits into Student & Professor (Derived Classes)
# - Pet (Base Class) --> Inherits into Cat, Dog, Fish (Derived Classes)
# "Is-a" Relationship:
# - A subclass is a more specialized version of its superclass
# - Example: A Student "is a" Person, but a Person is not necessarily a Student

# Basic Inheritance Syntax

# Super Class: The class being inherited from.
class Parent:
    pass

# Sub Class: The class that inherits from another class
class Child(Parent):
    pass

# Overriding Methods: Redefining a method from the parent class in the child class.
# 2 ways to approach it:
# - Completely change the method's functionality
# - Extend the method's functionality while retaining the original behaviour
# - __init__ is common to initialize both parent and child-specific attributes

class Parent:
    def greet(self):
        print("Hello from Parent!")

class Child(Parent):
    def greet(self): # Overriding the method
        print("Hello from Child!")

obj = Child()
obj.greet() # Output: Hello from Child!

# Multiple Inheritance: A child class inherits from multiple parent classes

class Parent1:
    def greet(self):
        print("Hello from Parent1!")

class Parent2:
    def farewell(self):
        print("Goodbye from Parent2!")

class Child(Parent1, Parent2):
    pass

obj = Child()
obj.greet() # Output: Hello from Parent1!
obj.farewell() # Output: Hello from Parent2!

# Week 5 OOP: Polymorphism and Abstraction
# Polymorphism: Allows objects of different classes to be treated as objects of the same class
# - Example: A single remote controlling different devices (TV, AC, etc.)
# - Key Idea: Same interface, different behaviours
# 2 types of Polymorphism:
# - Compile-time Polymorphism (not supported in Python)
# - Run-time Polymorphism (Supported in Python via method overriding and duck typing)

# Abstraction: Hiding complex implementation details while exposing only the necessary features
# - Simplifies code
# - Enhances security by restricting direct access to implementation details
# - Achieved through Abstract Base Classes (ABC)
# Benefits of Abstractions
# - Reduces Complexity: Hides unnecessary details, exposing only essential functionality
# - Increases Code Reusability: Encourages modular and reusable code
# - Enhances Maintainability: Enforces structure in larger projects
# - Promotes Separation of Concerns: Helps keep different parts of the code independent

# Method Overloading in Python: Using the same method name but with different parameters
# Python's Approach:
# - Python does not support traditional method overloading
# - Acheived using default arguments and *args

class Example:
    def display(self, msg="Hello"):
        print(msg)

obj = Example()
obj.display() #Output: Hello
obj.display("Hi there!") #Output: Hi there!

# Flexible Function Arguments (*args and **kwargs)
# - *args --> Allows passing a variable number of non-keyword arguments
# - **kwargs --> Allows passing a variable number of keyword arguments

def add_numbers(*args):
    return sum(args)

print(add_numbers(1, 2, 3)) # Output: 6
print(add_numbers(10, 20, 30, 40)) # Output: 100

# Method Overriding: A method in the child class redefines a method from the parent class
# Allows customizing or replacing the parent class behaviour

class Parent:
    def show(self):
        print("This is a the parent class")

class Child(Parent):
    def show(self): # Overriding the method
        print("This is the child class")

obj = Child()
obj.show() # Output: This is the child class

# Duck Typing in Python: "If it walks like a duck and quacks like a duck, it must be a duck."
# Python cares about behaviour, not explicit type checking
# Useful in frameworks, plugins, and APIs in the real world
# Ensure objects have the expected behaviour to avoid runtime errors

class Bird:
    def quack(self):
        print("Quack Quack!")

class Dog:
    def quack(self):
        print("I'm a dog, but I can quack!")

def make_it_quack(entity):
    entity.quack()

duck = Bird()
puppy = Dog()

make_it_quack(duck)  # Output: Quack Quack!
make_it_quack(puppy)  # Output: I'm a dog, but I can quack!

# Built-in Polymorphic Functions in Python
# Python provides built-in functions that work with multiple data types:
# - len(), max(), min(), sum(), etc

print(len("Hello")) # Output: 5
print(len([1, 2, 3, 4])) # Output: 4

print(max(10, 20, 5)) # Output: 20
print(max(["apple", "banana", "cherry"])) # Output: cherry (based on alphabetical order)

# Abstract Base Classes (ABC):
# - A blueprint for other classes that enforces method implementation in derived classes
# - Helps establish a common interface for different classes
# - Implemented by using the abc module
# - Define an abstract class with at least one abstract method

from abc import ABC, abstractmethod

class Animal(ABC):  # Abstract Base Class
    @abstractmethod # @abstractmethod forces subclasses to implement the method
    def make_sound(self):
        pass  # Must be implemented by subclasses

class Dog(Animal):
    def make_sound(self):
        return "Bark!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"

dog = Dog()
print(dog.make_sound())  # Output: Bark!

# Abstraction Example - Appliances
# Example Scenario:
# - Imagine an appliance abstract class with common methods
# - Subclasses like WashingMachine, Refrigerator, and Oven implement their specific functionalities

from abc import ABC, abstractmethod

class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass

class WashingMachine(Appliance):
    def turn_on(self):
        print("Washing Machine is now ON.")

class Refrigerator(Appliance):
    def turn_on(self):
        print("Refrigerator is cooling.")

# Creating objects
wm = WashingMachine()
fridge = Refrigerator()

wm.turn_on()  # Output: Washing Machine is now ON.
fridge.turn_on()  # Output: Refrigerator is cooling.

# The appliance class defines a common interface for all appliances
# Specific appliances implement their own versions of turn_on()
'''