
import re
from collections import Counter


class WordAnalyzer:

    def __init__(self, text):
        self.text = text

    # Remove email IDs before analysing words
    def remove_emails(self):
        return re.sub(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
            '',
            self.text
        )

    # Clean text and convert words to lowercase
    def get_words(self):
        clean_text = self.remove_emails()
        words = re.findall(r'\b\w+\b', clean_text.lower())
        return words

    # Count total words
    def count_words(self):
        return len(self.get_words())

    # Find unique words in alphabetical order
    def unique_words(self):
        return sorted(set(self.get_words()))

    # Count frequency of each word
    def word_frequency(self):
        return Counter(self.get_words())

    # Find five most frequent words
    def top_five_words(self):
        return self.word_frequency().most_common(5)

    # Search for a particular word
    def search_word(self, word):
        word = word.lower()
        return self.word_frequency().get(word, 0)
