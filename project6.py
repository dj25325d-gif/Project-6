import datetime
import os


class journal_manager:
    """Class that manages all journal file operations such as adding, viewing, searching, and deleting entries using file and exception handling."""

    def __init__(self):
        """Initializes the journal file name."""
        self.file_name = "journal.txt"

    def add_entry(self):
        """Asks the user to enter a journal entry and saves it with a timestamp using append file mode."""

        entry_text = input("""
Enter your journal entry:
""")

        current_time = datetime.datetime.now()
        formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")

        file = None

        try:
            file = open(self.file_name, "a")
            file.write("[" + formatted_time + "]\n")
            file.write(entry_text + "\n\n")

            print("""
Entry added successfully!
""")

        except:
            print("""
Error writing to file.
""")

        finally:
            if file:
                file.close()

    def view_entry(self):
        """Reads and displays all journal entries from the file. Shows a message if the file does not exist or is empty."""

        file = None

        try:
            file = open(self.file_name, "r")
            content = file.read()

            if content.strip() == "":
                print("""
No journal entries found. Start by adding a new entry first!
""")
            else:
                print("""
Your Journal Entries:
----------------------------
""")
                print(content)

        except:
            print("""
No journal entries found. Start by adding a new entry first!
""")

        finally:
            if file:
                file.close()

    def search_entry(self):
        """Searches the journal file for a keyword or date and displays matching entries if found."""

        keyword = input("""
Enter a keyword or date to search for the entry:
""")

        file = None

        try:
            file = open(self.file_name, "r")
            lines = file.readlines()

            matches = []

            for line in lines:
                if keyword.lower() in line.lower():
                    matches.append(line.strip())

            if matches:
                print("""
Matching Entries:
----------------------------
""")
                for match in matches:
                    print(match)

            else:
                print("""
No entries were found for the following keyword: """ + keyword)

        except:
            print("""
No entries were found for the following keyword: """ + keyword)

        finally:
            if file:
                file.close()

    def delete_entry(self):
        """Deletes the journal file after user confirmation and handles the case where the file does not exist."""

        confirm_delete = input("""
Are you sure you want to delete all entries? (yes/no):
""")

        if confirm_delete.lower() == "yes":

            if os.path.exists(self.file_name):
                try:
                    os.remove(self.file_name)
                    print("""
All journal entries have been deleted.
""")
                except:
                    print("""
Error deleting requested file.
""")
            else:
                print("""
No journal entries were found to be deleted.
""")

        else:
            print("""
Deletion cancelled.
""")

journal = journal_manager()

while True:

    print("""
Welcome to Personal Journal Manager!
Please select an option:

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit
""")

    try:
        user_choice = int(input("User Input:\n"))

        if user_choice == 1:
            journal.add_entry()

        elif user_choice == 2:
            journal.view_entry()

        elif user_choice == 3:
            journal.search_entry()

        elif user_choice == 4:
            journal.delete_entry()

        elif user_choice == 5:
            print("""
Thank you for using the Personal Journal Manager. Goodbye!
""")
            break

        else:
            print("""
Invalid option selected. Please select a valid option from the menu.
""")

    except:
        print("""
Invalid input selected. Please enter a number.
""")
