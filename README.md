# Contact Directory Management System (BST)

A simple, beginner-friendly command-line **Contact Directory Management System** implemented in Python using a manual **Binary Search Tree (BST)** as the primary data structure.

## Features
- **Add Contact**: Stores a contact's name, phone number, and email address in alphabetical order using the contact's name as the BST key (prevents duplicates and validates input).
- **Search Contact**: Case-insensitive contact lookup directly through the BST.
- **Delete Contact**: Removes a contact using standard BST deletion, handling all three cases:
  1. Node with no children (leaf node)
  2. Node with one child
  3. Node with two children (using the inorder successor)
- **Tree Traversals**:
  - **Inorder Traversal**: Displays all contacts in alphabetical order.
  - **Preorder Traversal**: Displays contacts in root-left-right order.
  - **Postorder Traversal**: Displays contacts in left-right-root order.
- **Persistent Storage**: Automatically loads contacts from `contacts.json` at startup and saves changes whenever contacts are added or deleted.

## Data Structures & Concepts Used
- Binary Search Tree (BST) with custom `Node` and `BinarySearchTree` classes
- Recursion for insertion, searching, deletion, and tree traversals
- Inorder successor (`find_min`) for two-child BST deletion
- JSON file handling using Python's built-in `json` and `os` modules

## Project Structure
```text
Contact_Directory/
├── main.py
├── contacts.json
└── README.md
```

## How to Run
1. Open a terminal in the `Contact_Directory` folder.
2. Run the program:
   ```bash
   python main.py
   ```
3. Follow the on-screen menu options (`1` to `7`).
