import json


def load_dictionary():
    with open("data/dictionaries/parts_dictionary_tr.json", "r", encoding="utf-8") as f:
        return json.load(f)


def get_part_data(part_name: str):
    dictionary = load_dictionary()
    key = part_name.lower()
    return dictionary.get(key)