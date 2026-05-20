def wordcount(words):
    count_dict = {}
    for word in words:
        if word in count_dict:
            count_dict[word] += 1
        else:
            count_dict[word] = 1
    return count_dict


words_input = input("Enter a list of words separated by spaces: ")
words_list = words_input.split()
result = wordcount(words_list)
print(result)