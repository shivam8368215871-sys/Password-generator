def print_formatted_table(**kwargs):
    """
    Print keyword arguments as a formatted table.
    """
    if not kwargs:
        print("No data to display.")
        return

    key_width = max(len(str(key)) for key in kwargs)
    value_width = max(len(str(value)) for value in kwargs.values())

    separator = f"+-{'-' * key_width}-+-{'-' * value_width}-+"
    print(separator)
    print(f"| {'Key'.ljust(key_width)} | {'Value'.ljust(value_width)} |")
    print(separator)

    for key, value in kwargs.items():
        print(f"| {str(key).ljust(key_width)} | {str(value).ljust(value_width)} |")

    print(separator)


if __name__ == "__main__":
    print_formatted_table(name="Alice", age=30, city="New York", occupation="Developer")