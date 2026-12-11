import json
import os


# Path to contacts.json in the same folder as main.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTACTS_FILE = os.path.join(BASE_DIR, "contacts.json")


class Node:
    """Represents a single contact node in the Binary Search Tree."""

    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email
        self.left = None
        self.right = None


class BinarySearchTree:
    """Binary Search Tree (BST) that stores contacts ordered by name."""

    def __init__(self):
        self.root = None

    def insert(self, name, phone, email):
        """Insert a new contact into the BST. Returns False if duplicate name."""
        self.root, inserted = self._insert_recursive(self.root, name, phone, email)
        return inserted

    def _insert_recursive(self, current_node, name, phone, email):
        # Base case: reached an empty spot in the tree, create a new node
        if current_node is None:
            return Node(name, phone, email), True

        new_key = name.lower()
        current_key = current_node.name.lower()

        # Compare alphabetically (case-insensitive) to choose left or right subtree
        if new_key < current_key:
            current_node.left, inserted = self._insert_recursive(
                current_node.left, name, phone, email
            )
            return current_node, inserted
        elif new_key > current_key:
            current_node.right, inserted = self._insert_recursive(
                current_node.right, name, phone, email
            )
            return current_node, inserted
        else:
            # Duplicate contact name is not allowed
            return current_node, False

    def search(self, name):
        """Search for a contact by name (case-insensitive). Returns Node or None."""
        return self._search_recursive(self.root, name.lower())

    def _search_recursive(self, current_node, target_key):
        # Base case: empty subtree or matching node found
        if current_node is None:
            return None

        current_key = current_node.name.lower()

        if target_key == current_key:
            return current_node
        elif target_key < current_key:
            return self._search_recursive(current_node.left, target_key)
        else:
            return self._search_recursive(current_node.right, target_key)

    def find_min(self, node):
        """Find and return the node with the smallest key in a subtree."""
        current = node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def delete(self, name):
        """Delete a contact by name. Returns True if deleted, False if not found."""
        self.root, deleted = self._delete_recursive(self.root, name.lower())
        return deleted

    def _delete_recursive(self, current_node, target_key):
        # Base case: contact not found
        if current_node is None:
            return None, False

        current_key = current_node.name.lower()

        if target_key < current_key:
            current_node.left, deleted = self._delete_recursive(
                current_node.left, target_key
            )
            return current_node, deleted
        elif target_key > current_key:
            current_node.right, deleted = self._delete_recursive(
                current_node.right, target_key
            )
            return current_node, deleted
        else:
            # Node to be deleted is found
            # Case 1: Node with no children (leaf node)
            if current_node.left is None and current_node.right is None:
                return None, True

            # Case 2: Node with only one child
            if current_node.left is None:
                return current_node.right, True
            if current_node.right is None:
                return current_node.left, True

            # Case 3: Node with two children
            # Replace with the inorder successor (smallest node in right subtree)
            successor = self.find_min(current_node.right)
            current_node.name = successor.name
            current_node.phone = successor.phone
            current_node.email = successor.email

            # Delete the inorder successor from the right subtree
            current_node.right, _ = self._delete_recursive(
                current_node.right, successor.name.lower()
            )
            return current_node, True

    def inorder_traversal(self):
        """Return contacts in inorder sequence (Left -> Root -> Right)."""
        contacts = []
        self._inorder_recursive(self.root, contacts)
        return contacts

    def _inorder_recursive(self, current_node, contacts):
        if current_node is not None:
            self._inorder_recursive(current_node.left, contacts)
            contacts.append(current_node)
            self._inorder_recursive(current_node.right, contacts)

    def preorder_traversal(self):
        """Return contacts in preorder sequence (Root -> Left -> Right)."""
        contacts = []
        self._preorder_recursive(self.root, contacts)
        return contacts

    def _preorder_recursive(self, current_node, contacts):
        if current_node is not None:
            contacts.append(current_node)
            self._preorder_recursive(current_node.left, contacts)
            self._preorder_recursive(current_node.right, contacts)

    def postorder_traversal(self):
        """Return contacts in postorder sequence (Left -> Right -> Root)."""
        contacts = []
        self._postorder_recursive(self.root, contacts)
        return contacts

    def _postorder_recursive(self, current_node, contacts):
        if current_node is not None:
            self._postorder_recursive(current_node.left, contacts)
            self._postorder_recursive(current_node.right, contacts)
            contacts.append(current_node)

    def is_empty(self):
        """Return True if the BST has no contacts."""
        return self.root is None


def save_contacts(bst, filename=CONTACTS_FILE):
    """Save all contacts from the BST to a JSON file using preorder traversal."""
    # Preorder traversal preserves the BST structure when contacts are reloaded
    nodes = bst.preorder_traversal()
    data = []
    for node in nodes:
        data.append({
            "name": node.name,
            "phone": node.phone,
            "email": node.email
        })

    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError as error:
        print(f"Error saving contacts: {error}")


def load_contacts(bst, filename=CONTACTS_FILE):
    """Load saved contacts from a JSON file into the BST."""
    if not os.path.exists(filename):
        return

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return
            data = json.loads(content)

        if isinstance(data, list):
            for item in data:
                name = item.get("name", "").strip()
                phone = item.get("phone", "").strip()
                email = item.get("email", "").strip()
                if name and phone and email:
                    bst.insert(name, phone, email)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Warning: Could not load contacts from file ({error}). Starting empty.")


def is_valid_phone(phone):
    """Validate basic phone number (digits with optional +, -, spaces, parentheses)."""
    if not phone:
        return False

    allowed_chars = set("0123456789+-() ")
    for char in phone:
        if char not in allowed_chars:
            return False

    digits = [char for char in phone if char.isdigit()]
    return 7 <= len(digits) <= 15


def is_valid_email(email):
    """Validate basic email format."""
    if not email or " " in email:
        return False
    if "@" not in email:
        return False
    local_part, domain_part = email.split("@", 1)
    return bool(local_part) and "." in domain_part and not domain_part.startswith(".")


def display_contact(node, index=None):
    """Print details of a single contact node."""
    prefix = f"{index}. " if index is not None else ""
    print(f"{prefix}Name  : {node.name}")
    print(f"   Phone : {node.phone}")
    print(f"   Email : {node.email}")
    print("-" * 40)


def display_traversal(bst, traversal_type):
    """Display contacts using the requested BST traversal method."""
    if bst.is_empty():
        print("\nContact directory is empty.")
        return

    if traversal_type == "inorder":
        contacts = bst.inorder_traversal()
        title = "CONTACTS (INORDER - ALPHABETICAL)"
    elif traversal_type == "preorder":
        contacts = bst.preorder_traversal()
        title = "CONTACTS (PREORDER)"
    else:
        contacts = bst.postorder_traversal()
        title = "CONTACTS (POSTORDER)"

    print(f"\n--- {title} ---")
    for index, contact in enumerate(contacts, start=1):
        display_contact(contact, index)


def handle_add_contact(bst):
    """Prompt user for contact details and insert into the BST."""
    print("\n--- ADD NEW CONTACT ---")
    name = input("Enter Name         : ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    # Check early if name already exists in the BST
    if bst.search(name) is not None:
        print(f"Error: A contact with the name '{name}' already exists.")
        return

    phone = input("Enter Phone Number : ").strip()
    if not is_valid_phone(phone):
        print("Error: Invalid phone number. Please enter 7 to 15 digits.")
        return

    email = input("Enter Email Address: ").strip()
    if not is_valid_email(email):
        print("Error: Invalid email address (example: name@example.com).")
        return

    if bst.insert(name, phone, email):
        save_contacts(bst)
        print(f"\nSuccess: Contact '{name}' added and saved.")
    else:
        print(f"\nError: Contact '{name}' already exists.")


def handle_search_contact(bst):
    """Prompt user for a name and search in the BST."""
    if bst.is_empty():
        print("\nContact directory is empty.")
        return

    print("\n--- SEARCH CONTACT ---")
    name = input("Enter Name to search: ").strip()
    if not name:
        print("Error: Search name cannot be empty.")
        return

    result = bst.search(name)
    if result is not None:
        print("\nContact Found:")
        print("-" * 40)
        print(f"Name  : {result.name}")
        print(f"Phone : {result.phone}")
        print(f"Email : {result.email}")
        print("-" * 40)
    else:
        print(f"\nContact '{name}' not found.")


def handle_delete_contact(bst):
    """Prompt user for a name and delete the contact from the BST."""
    if bst.is_empty():
        print("\nContact directory is empty.")
        return

    print("\n--- DELETE CONTACT ---")
    name = input("Enter Name to delete: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    if bst.delete(name):
        save_contacts(bst)
        print(f"\nSuccess: Contact '{name}' deleted.")
    else:
        print(f"\nContact '{name}' not found.")


def print_menu():
    """Display the console menu."""
    print("\n========================================")
    print("       CONTACT DIRECTORY SYSTEM")
    print("========================================\n")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. Display Contacts (Inorder)")
    print("5. Display Contacts (Preorder)")
    print("6. Display Contacts (Postorder)")
    print("7. Exit\n")


def main():
    """Run the Contact Directory Management System."""
    bst = BinarySearchTree()
    load_contacts(bst)

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            handle_add_contact(bst)
        elif choice == "2":
            handle_search_contact(bst)
        elif choice == "3":
            handle_delete_contact(bst)
        elif choice == "4":
            display_traversal(bst, "inorder")
        elif choice == "5":
            display_traversal(bst, "preorder")
        elif choice == "6":
            display_traversal(bst, "postorder")
        elif choice == "7":
            print("\nExiting Contact Directory System. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
