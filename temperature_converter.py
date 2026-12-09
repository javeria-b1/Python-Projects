#                          Temperature Converter

# Simple Temperature Converter 
name = input("Enter your name: ")
project_name = "Temperature Converter"

print("Hello",name,"Welcome to",project_name.title())

# # units in tuple
# units = ("celsius","kelvin","fahrenheit")               # un_comment if you want to show units individually
# print("the units of temperature converter are", units)

# sybmols of units in dictionaries
unit_symbols = {
    "celsius":"C",
    "kelvin":"K",
    "fahrenheit":"F"
}
print("The symbols of units are", unit_symbols)


def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def fahrenheit_to_kelvin(f):
    return (f - 32)* 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15 

def kelvin_to_fahrenheit(k):
    return (k - 273.15)* 9/5 +32


def convert(value, from_unit, to_unit):
    # Step 1: change everything to Celsius
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = fahrenheit_to_celsius(value)
    else:
        celsius = kelvin_to_celsius(value)



    # Step 2: change Celsius to unit in which you want to convert
    if to_unit == "C":
        return celsius
    elif to_unit == "F":
        return celsius_to_fahrenheit(celsius)
    else:
        return celsius_to_kelvin(celsius)

# taking query(temp.) from the user
def get_number():
    while True:
        try:
            return float(input("Enter temperature: "))
        except ValueError:
            print("Please enter a valid number.")


#asking from which unit user want to covert
def get_unit(message):
    units = ["C", "F", "K"]
    while True:
        unit = input(message).upper()
        if unit in units:
            return unit
        print("Please enter C, F or K.")


# converter code using while loop
history = []

while True:
    print("\n1. Convert temperature")
    print("2. Show history")
    print("3. Exit")
    choice = input("Enter a number(1,2,3): ")

    if choice == "1":
        value = get_number()
        from_unit = get_unit("From (C/F/K): ")
        to_unit = get_unit("To (C/F/K): ")

        result = convert(value, from_unit, to_unit)
        result = round(result, 2)

        is_answer = f"{value} {from_unit} = {result} {to_unit}"
        print("Result:", is_answer)
        history.append(is_answer)

    elif choice == "2":
        if len(history) == 0:
            print("No history yet.")
        else:
            for item in history:
                print(item)

    elif choice == "3":
        print("Thanks for using Temperature converter, Goodbye!")
        break

    else:
        print("Invalid choice.")




              