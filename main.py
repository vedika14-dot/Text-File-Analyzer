
import os
import re
import shutil
from datetime import datetime

from word_analyzer import WordAnalyzer


class TextFileAnalyzer:

    def __init__(self):
        self.filename = ""

    # Read the input file
    def read_file(self):
        self.filename = input("Enter file name: ")

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                text = file.read()

            if not text.strip():
                print("Error: The file is empty.")
                return None

            return text

        except FileNotFoundError:
            print("Error: File not found.")
            return None

        except Exception as e:
            print("Error:", e)
            return None

    # Display file contents
    def display_file(self, text):
        print("\n----- FILE CONTENTS -----")
        print(text)

    # Create backup
    def backup_file(self):
        backup_name = input("Enter backup file name: ")

        try:
            if os.path.abspath(backup_name) == os.path.abspath(self.filename):
                print("Error: Backup cannot overwrite the original file.")
                return

            if os.path.exists(backup_name):
                print("Error: Backup file already exists.")
                return

            shutil.copy2(self.filename, backup_name)
            print("Backup created successfully:", backup_name)

        except FileNotFoundError:
            print("Error: Original file not found.")

        except Exception as e:
            print("Error:", e)

    # File statistics
    def file_statistics(self, text):
        analyzer = WordAnalyzer(text)

        print("\nLines :", len(text.splitlines()))
        print("Words :", analyzer.count_words())
        print("Characters :", len(text))

    # Extract email IDs
    def extract_emails(self, text):
        emails = re.findall(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
            text
        )

        print("\nEmail IDs:")
        if emails:
            for email in emails:
                print(email)
        else:
            print("No email IDs found.")

        return emails

    # Save timestamped report
    def save_report(self, text):
        analyzer = WordAnalyzer(text)
        emails = re.findall(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
            text
        )

        os.makedirs("reports", exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_name = f"reports/report_{timestamp}.txt"

        with open(report_name, "w", encoding="utf-8") as report:
            report.write("TEXT FILE ANALYZER REPORT\n")
            report.write("=========================\n")
            report.write("Date and Time: " + datetime.now().strftime("%d-%m-%Y %H:%M:%S") + "\n\n")

            report.write("FILE STATISTICS\n")
            report.write("Lines: " + str(len(text.splitlines())) + "\n")
            report.write("Words: " + str(analyzer.count_words()) + "\n")
            report.write("Characters: " + str(len(text)) + "\n\n")

            report.write("UNIQUE WORDS\n")
            report.write(", ".join(analyzer.unique_words()) + "\n\n")

            report.write("WORD FREQUENCY\n")
            for word, count in analyzer.word_frequency().items():
                report.write(f"{word}: {count}\n")

            report.write("\nTOP FIVE WORDS\n")
            for word, count in analyzer.top_five_words():
                report.write(f"{word}: {count}\n")

            report.write("\nEMAIL IDs\n")
            for email in emails:
                report.write(email + "\n")

        print("Report saved successfully:", report_name)


# Main menu
def main():

    app = TextFileAnalyzer()
    text = app.read_file()

    if text is None:
        return

    analyzer = WordAnalyzer(text)

    while True:
        print("\n===== TEXT FILE ANALYZER =====")
        print("1. Display file")
        print("2. Backup file")
        print("3. File statistics")
        print("4. Unique words")
        print("5. Word frequency")
        print("6. Search a word")
        print("7. Extract email IDs")
        print("8. Save report")
        print("0. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                app.display_file(text)

            elif choice == 2:
                app.backup_file()

            elif choice == 3:
                app.file_statistics(text)

            elif choice == 4:
                print("\nUnique words:")
                print(", ".join(analyzer.unique_words()))

            elif choice == 5:
                print("\nWord frequency:")
                for word, count in analyzer.word_frequency().items():
                    print(f"{word}: {count}")

                print("\nTop five frequent words:")
                print(analyzer.top_five_words())

            elif choice == 6:
                word = input("Enter word to search: ")
                count = analyzer.search_word(word)
                print(f"'{word.lower()}' occurs {count} times.")

            elif choice == 7:
                app.extract_emails(text)

            elif choice == 8:
                app.save_report(text)

            elif choice == 0:
                print("Thank you for using Text File Analyzer!")
                break

            else:
                print("Invalid choice. Please enter a number from 0 to 8.")

        except ValueError:
            print("Invalid input. Please enter a number from 0 to 8.")


if __name__ == "__main__":
    main()
