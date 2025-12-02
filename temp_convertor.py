def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter choice: "))
value = float(input("Enter temperature value: "))

if choice == 1:
    print("Fahrenheit:", celsius_to_fahrenheit(value))
elif choice == 2:
    print("Celsius:", fahrenheit_to_celsius(value))
else:
    print("Invalid choice")
