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


def sort_on(items):
    return items["num"]


def sort_dict(char_dict: dict[str: int]) -> dict:

    dict_list = []
    for key, value in char_dict.items():
        dict_list.append({'char': key, 'num': value})

    dict_list.sort(reverse=True, key=sort_on)

    sorted_dict = {i['char']: i['num'] for i in dict_list}

    return sorted_dict