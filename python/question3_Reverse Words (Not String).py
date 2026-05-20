def reverse_words(s):
    """
    Reverse the order of words in a string.
    
    Args:
        s: Input string with words separated by spaces
        
    Returns:
        String with words in reversed order
    """
    words = s.split()
    return ' '.join(reversed(words))


# Example usage
if __name__ == "__main__":
    text = input("Enter a string: ")
    result = reverse_words(text)
    print(result)  