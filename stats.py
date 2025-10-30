def get_num_words(book_text):
    return len(book_text.split())

def get_character_counts(book_text):
    char_dict = {}
    for char in book_text:
        if (char.lower() in char_dict):
            char_dict[char.lower()] += 1
        else:
            char_dict[char.lower()] = 1
    
    return char_dict

def sort_on(char_counts):
    return char_counts["num"]

def get_sorted_counts(char_dict):
    dict_list = []
    for char in char_dict:
        dict_list.append({"char": char, "num": char_dict[char]})
    
    dict_list.sort(reverse = True, key = sort_on)

    return dict_list