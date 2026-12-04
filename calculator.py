# SCCM4910 lab project - a four operation calculator
import math

def add(a, b):
	return a+b

def subtract(a, b):
	return a-b

def multiply(a, b):
	return a*b

def divide(a, b):
	return a/b 

def circle_area(radius):
    if radius < 0:
        return "Error"
    return math.pi * radius ** 2

def main():
	while True:
		a = float(input("first number: "))
		op = input("operator (+ - * /): ")
		b = float(input("second number: "))

		if op == "+":
			print("Result: ", add(a, b))

		elif op == "-":
			print("Result: ", subtract(a, b))

		elif op == "*":
			print("Result: ", multiply(a, b))
		
		elif op == "/":
			print("Result: ", divide(a, b))

		else:
			print("Unknown operator: ", op)

if __name__ == "__main__":
	main()
