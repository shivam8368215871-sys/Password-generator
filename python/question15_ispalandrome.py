def ispalandrome(s):

    for i in range(len(s) // 2):
        if s[i] != s[len(s) - 1 - i]:
            return False
    return True

if __name__ == "__main__":
    word = input("Enter a word: ")
    if ispalandrome(word):
        print(f"{word} is a palindrome.")
    else:
        print(f"{word} is not a palindrome.")