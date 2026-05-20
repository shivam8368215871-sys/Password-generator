def calculator_library(*args , operation='sum'):

    if not args:
        return None
    
    if operation == 'sum':
        return sum(args)
    
    elif operation == 'subtract':
        result = args[0]
        for num in args[1:]:
            result -= num
        return result
    
    elif operation == 'multiply':
        result = 1
        for num in args:
            result *= num
        return result
    
    elif operation == 'divide':
        result = args[0]
        for num in args[1:]:
            result /= num
        return result
    
if __name__ == "__main__":
    numbers = input("Enter numbers separated by space: ")
    operation = input("Enter the operation (sum, subtract, multiply, divide): ")
    
    try:
        num_list = [float(num) for num in numbers.split()]
        result = calculator_library(*num_list, operation=operation)
        print(f"The result of {operation} is: {result}")
    except ValueError as e:
        print(e)