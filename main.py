def get_book_text(path_to_file):
        with open(path_to_file) as f:
            return f.read()
        
def count_words(text):
       words = text.split()
       return len(words)
        

def main():
        path = "books/frankenstein.txt"
        file_contents = get_book_text(path)
        word_count = count_words(file_contents)
        print(f"{word_count} words found in the document")

main()


