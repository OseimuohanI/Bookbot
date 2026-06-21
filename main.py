import sys

from stats import char_count, chars_dict_to_sorted_list, count_words


def get_book_text(file_path: str) -> str:
    with open(file_path) as file:
        return file.read()


def print_report(book_path: str, word_count: int, tally: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for mark in tally:
        if not mark[0].isalpha():
            continue
        else:
            print(f"{mark[0]}: {mark[1]}")
    print("============= END ===============")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]  # "books/frankenstein.txt"
    book = get_book_text(book_path)
    no_words = count_words(book)
    frequency = char_count(book)
    sorted = chars_dict_to_sorted_list(frequency)

    print_report(book_path, no_words, sorted)


main()
