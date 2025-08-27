from stats import get_num_words, get_characters, sort_dict
import sys

def get_book_text(filepath: str) -> str:
    with open(filepath) as reader:
        file = reader.read()

    return file


def main():
    if len(sys.argv) != 2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)

    filepath = sys.argv[1]

    book = get_book_text(filepath)
    num_words = get_num_words(book)
    char_dict = get_characters(book)
    sorted_dict = sort_dict(char_dict)
    
    print('''============ BOOKBOT ============\nAnalyzing book found at books/frankenstein.txt...\n----------- Word Count ----------''')
    print(f'Found {num_words} total words')
    print('--------- Character Count -------')

    for key, value in sorted_dict.items():
        if key.isalpha():
            print(f'{key}: {value}')

    return


main()