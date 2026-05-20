input_data = input("Enter the string: ")

if input_data.isdigit():
    print("The input is a number.")

elif input_data.isalpha():
    print("The input is a string.")

else:
    print("The input is a mix of numbers and letters or special characters.")