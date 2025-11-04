# https://pynative.com/python-input-and-output-exercise/
# Exercise 1: Accept Numbers From User
"""
Write a program to accept two integer numbers from the user and calculate their product.
"""


def product(x, y):
    """
    returns the product of two numbers
    """
    return x * y


NUM1 = int(input("Enter the first number: "))
NUM2 = int(input("Enter the first number: "))
prod = product(NUM1, NUM2)
print(f"The product of {NUM1} and {NUM2} is: {prod}")
