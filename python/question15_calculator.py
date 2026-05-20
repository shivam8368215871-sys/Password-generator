def calculate(*args, operation='sum'):
    if not args:
        return None
    if operation == 'sum':
        return sum(args)
    elif operation == 'average':
        return sum(args) / len(args)
    elif operation == 'max':
        return max(args)
    elif operation == 'min':
        return min(args)
    else:
        raise ValueError("Invalid operation")
    

if __name__ == "__main__":
    numbers = input("Enter numbers separated by space: ")
    operation = input("Enter the operation (sum, average, max, min): ")
    
    try:
        num_list = [float(num) for num in numbers.split()]
        result = calculate(*num_list, operation=operation)
        print(f"The result of {operation} is: {result}")
    except ValueError as e:
        print(e)