import sys
from stats import chars_dict_to_sorted_list, count_words, count_characters 

def get_book_text(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def print_report(book_path, num_words, chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in chars_sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

def main():
# python3 main.py books/frankenstein.txt will result in a sys.argv list that looks like this:
# ['main.py', 'books/frankenstein.txt']  
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)

    num_words = count_words(text=book_text)

    char_counts_dict = count_characters(text=book_text) #dict
    chars_sorted_list =  chars_dict_to_sorted_list(char_counts_dict)

    print_report(book_path, num_words, chars_sorted_list)
    
if __name__ == "__main__":
    main()