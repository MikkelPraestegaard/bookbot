from stats import get_num_words, get_characters

def get_book_text(filepath: str) -> str:
    with open(filepath) as reader:
        file = reader.read()

    return file


def main():
    filepath = "books/frankenstein.txt"

    book = get_book_text("books/frankenstein.txt")
    num_words = get_num_words(book)
    print(f'{num_words} words found in the document')
    char_dict = get_characters(book)
    print(char_dict)
    return


main()