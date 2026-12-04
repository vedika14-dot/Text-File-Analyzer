
from word_analyzer import WordAnalyzer

with open("sample.txt", "r", encoding="utf-8") as file:
    text = file.read()

analyzer = WordAnalyzer(text)

print("Total words:", analyzer.count_words())

print("\nUnique words:")
print(analyzer.unique_words())

print("\nWord frequency:")
print(analyzer.word_frequency())

print("\nTop five frequent words:")
print(analyzer.top_five_words())

print("\nSearch result:")
print("Python occurs", analyzer.search_word("Python"), "times")
