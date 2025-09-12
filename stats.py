def count_words(text):
    return len(text.split())

def count_characters(text):
    text = text.lower()
    char_counts = {}
    for i in text:
        if i in char_counts:
            char_counts[i] += 1
        else:
            char_counts[i] = 1
    return char_counts

def chars_dict_to_sorted_list(char_counts):
    char_counts_lst = [{'char': key, 'num': value} for key, value in char_counts.items()]
    char_counts_lst.sort(reverse=True, key=lambda x: x['num'])
    return char_counts_lst
