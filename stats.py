def count_words(book: str) -> int:
    split = book.split()
    return len(split)


def sort_on(char: tuple[str, int]) -> int:
    return char[1]


def chars_dict_to_sorted_list(tally: dict[str, int]) -> list[tuple[str, int]]:
    tally_list = []

    for char in tally:
        count = tally[char]
        tally_list.append((char, count))

    return sorted(tally_list, reverse=True, key=sort_on)


def char_count(book: str) -> dict[str, int]:
    tally = {}
    for word in book:
        word = word.lower()
        for char in word:
            tally[char] = tally.get(char, 0) + 1
    return tally
