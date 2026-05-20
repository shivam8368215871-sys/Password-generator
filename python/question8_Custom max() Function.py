def my_max(*args):
    if not args:
        raise ValueError("my_max() arg is an empty sequence")
    
    max_value = args[0]
    for value in args[1:]:
        if value > max_value:
            max_value = value
    
    return max_value