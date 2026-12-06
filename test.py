from main import *

num1 = Complex(8, 9)
num2 = Complex(2, 2)

cnum1 = complex(8, 9)
cnum2 = complex(2, 2)

print("Python Class:\n")
print(f"value = 5 \nAddition: {str(cnum1 + 5)}")
print(f"Complex Addition: {str(cnum1 + cnum2)}")

print(f"Subtraction: {str(cnum1 + 5)}")
print(f"Complex Subtraction: {str(cnum1 - cnum2)}")

print(f"value = 2 \nMultiplication: {str(cnum1 * 2)}")
print(f"Complex Multiplication: {str(cnum1 * cnum2)}")

print(f"Division: {str(cnum1 / 2)}")
print(f"Complex Division: {str(cnum1 / cnum2)}\n\n")


print("Faith's Class:\n")

print(f"value = 5 \nAddition: {num1.add(5).roundedString()}")
print(f"Complex Addition: {num1.add(num2).roundedString()}")

print(f"Subtraction: {num1.subtract(5).roundedString()}")
print(f"Complex Subtraction: {num1.subtract(num2).roundedString()}")

print(f"value = 2 \nMultiplication: {num1.multiply(2).roundedString()}")
print(f"Complex Multiplication: {num1.multiply(num2).roundedString()}")

print(f"Division: {num1.divide(2).roundedString()}")
print(f"Complex Division: {num1.divide(num2).roundedString()}")
