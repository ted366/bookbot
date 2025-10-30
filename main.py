import sys
from stats import get_num_words
from stats import get_character_counts
from stats import get_sorted_counts

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()
    
def main():
    if (len(sys.argv) != 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        filename = sys.argv[1]
        file_text = get_book_text(filename)
        num_words = get_num_words(file_text)
        char_counts = get_character_counts(file_text)
        sorted_counts = get_sorted_counts(char_counts)
        
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {filename}...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        for count in sorted_counts:
            if (count["char"].isalpha()):
                print(f"{count["char"]}: {count["num"]}")
        print("============= END ===============")

main()