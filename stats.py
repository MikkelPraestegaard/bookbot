def get_num_words(file: str) -> int:
    num_words = len(file.split())

    return num_words

def get_characters(file: str) -> dict[str: int]:
    
    char_dict = {}
    for char in file:
        char = char.lower()

        if char in char_dict.keys():
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    
    return char_dict