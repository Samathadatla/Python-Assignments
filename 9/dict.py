from typing import Dict, List, Tuple


class PhoneBook:
    """A simple phone-book manager backed by a Python dictionary."""

    def __init__(self) -> None:
        self._contacts: Dict[str, str] = {}

    def add_contact(self, name: str, number: str) -> None:
        """Adds a new contact or updates the number if the name already exists."""
        self._contacts[name] = number

    def remove_contact(self, name: str) -> None:
        """Removes a contact by name; does nothing if the name is not found."""
        self._contacts.pop(name, None)

    def get_number(self, name: str) -> str | None:
        """Returns the phone number for the given name, or None if not found."""
        return self._contacts.get(name)

    def search_by_prefix(self, prefix: str) -> List[str]:
        """Returns a sorted list of contact names starting with prefix (case-insensitive)."""
        prefix_lower = prefix.lower()
        matches = [
            name for name in self._contacts if name.lower().startswith(prefix_lower)
        ]
        return sorted(matches)

    def list_contacts(self) -> List[Tuple[str, str]]:
        """Returns all contacts as a list of (name, number) tuples, sorted by name."""
        return sorted(self._contacts.items())

    def save_to_file(self, path: str) -> None:
        """Writes all contacts to a text file in the format 'name:number'."""
        with open(path, "w", encoding="utf-8") as file:
            for name, number in self._contacts.items():
                file.write(f"{name}:{number}\n")

    def load_from_file(self, path: str) -> None:
        """Reads 'name:number' lines from a file, overwriting existing contacts."""
        new_contacts: Dict[str, str] = {}
        # open() naturally raises FileNotFoundError if the path does not exist
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                cleaned_line = line.strip()
                if cleaned_line:
                    # split(":", 1) safely handles colons if they ever appear in the number
                    name, number = cleaned_line.split(":", 1)
                    new_contacts[name] = number

        self._contacts = new_contacts
if __name__ == "__main__":
    pb = PhoneBook()

    # 1. Add and update contacts
    pb.add_contact("Aarav Sharma", "+91-9876543210")
    pb.add_contact("Ananya Verma", "+91-9123456780")
    pb.add_contact("Rohan Nair", "+91-9988776655")
    pb.add_contact("Aarav Sharma", "+91-9000011111")  # Updates Aarav's number

    # 2. Lookup & Prefix Search
    print("Aarav's number:", pb.get_number("Aarav Sharma"))
    print("Unknown lookup:", pb.get_number("Vikram Rao"))
    print("Starts with 'a':", pb.search_by_prefix("a"))

    # 3. List & Remove
    print("All contacts:", pb.list_contacts())
    pb.remove_contact("Rohan Nair")
    pb.remove_contact("Non Existent")  # Does nothing

    # 4. Persistence
    pb.save_to_file("contacts.txt")

    new_pb = PhoneBook()
    new_pb.load_from_file("contacts.txt")
    print("Loaded contacts:", new_pb.list_contacts())
