def count(vowel):
    count = 0
    for i in vowel:
        if i in "aeiouAEIOU":
            count += 1
    return count


vowel = "shivam"
print(count(vowel))