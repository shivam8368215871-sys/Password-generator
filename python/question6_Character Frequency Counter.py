text_input = input("Enter a string: ")
frequenccy = {}

for char in text_input:
    if char in frequenccy:
        frequenccy[char] += 1
    else:
        frequenccy[char] = 1

for char, count in frequenccy.items():
    print(f"{char}: {count}")