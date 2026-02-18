# 📂 File Operator (Python CLI)

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Project](https://img.shields.io/badge/Project-Portfolio-important)
![Concepts](https://img.shields.io/badge/Concepts-OOP%20%7C%20File%20Handling%20%7C%20Exceptions-blueviolet)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Project Overview

**File Operator** is a command-line Python application designed to manage journal-style text entries through file operations.

The program allows users to create, view, search, and delete entries stored in a file while demonstrating safe file handling, exception handling, and object-oriented programming principles.

Each entry is automatically timestamped, making the application practical and reflective of real-world file management systems.

```
project6.py
```

---

## 🎯 Key Skills Demonstrated

* Object-Oriented Programming (OOP)
* File handling (read/write/append/delete)
* Exception handling with try/except/finally
* CLI application design
* Data persistence
* String searching and filtering
* User input validation
* Working with timestamps

---

## 🧭 System Architecture

```mermaid
flowchart TD
    A[Start Program] --> B[Display Menu]
    B --> C{User Choice}
    C -->|1| D[Add Entry]
    C -->|2| E[View Entries]
    C -->|3| F[Search Entries]
    C -->|4| G[Delete Entries]
    C -->|5| H[Exit]
    D --> B
    E --> B
    F --> B
    G --> B
```

---

## 🧱 Core Class Design

```mermaid
classDiagram
    class journal_manager {
        file_name
        add_entry()
        view_entry()
        search_entry()
        delete_entry()
    }
```

---

# 🖥️ Application Walkthrough

## 🏠 Main Menu

The program starts with a menu that allows users to select different file operations. The menu repeats until the user chooses to exit.

📸 Screenshot — Main Menu

![Main Menu](mainmenu.png)

---

## ⚠️ Invalid Option Handling

The system gracefully handles invalid menu selections and prompts the user to choose a valid option.

📸 Screenshot — Invalid Option

![Invalid Entry](invalidentry.png)

---

## ✍️ Option 1 — Add a New Entry

Users can write an entry which is saved with a timestamp using append file mode.

Concepts demonstrated:

* File writing
* Timestamp generation
* Exception handling

📸 Screenshot — Add Entry

![Add Entry](opt1.png)

---

## 📖 Option 2 — View All Entries

Displays all stored entries. If no entries exist, the program shows a helpful message.

Concepts demonstrated:

* File reading
* Empty file handling

📸 Screenshot — View Entries

![View Entries](opt2.png)

---

## 🔍 Option 3 — Search for an Entry

Allows users to search entries using a keyword or date.

Concepts demonstrated:

* String matching
* Iterating through file lines

📸 Screenshot — Search Entries

![Search Entries](opt3.png)

---

## 🗑️ Option 4 — Delete All Entries

Deletes the file after confirmation from the user.

Concepts demonstrated:

* File deletion
* Confirmation prompts
* OS module usage

📸 Screenshot — Delete Entries

![Delete Entries](opt4.png)

---

## 👋 Option 5 — Exit Program

Gracefully exits the program and thanks the user.

📸 Screenshot — Exit Message

![Exit](opt5.png)

---

## 🧠 Core Concepts Implemented

✅ File persistence
✅ Exception handling
✅ CLI menu loop
✅ Timestamp formatting
✅ Object-oriented design
✅ Safe file operations
✅ User-friendly messaging

---

## ▶️ How to Run

```bash
git clone <repository-url>
cd <project-folder>
python project6.py
```

---

## 📁 Project Structure

```
├── project6.py
├── journal.txt (created automatically)
├── mainmenu.png
├── invalidentry.png
├── opt1.png
├── opt2.png
├── opt3.png
├── opt4.png
├── opt5.png
└── README.md
```

---

## 💼 Portfolio Value

This project demonstrates the ability to build a real-world CLI application that safely manages persistent data.

It highlights strong understanding of:

* File system operations
* Error handling
* Program structure
* Object-oriented programming
* CLI user experience

---

## 🔮 Possible Enhancements

* Add edit entry feature
* Add entry IDs
* Add pagination
* Convert to GUI using Tkinter
* Add encryption for privacy
* Add unit tests
* Add logging system
* Export entries to PDF/CSV
* Build web version using Flask

---

## 📜 License

MIT License

---

## 👤 Author

Developed as part of a Python portfolio focused on building real-world applications using file handling and OOP principles.

---

⭐ If you found this project helpful, consider starring the repository!
