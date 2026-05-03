# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
import csv
from datetime import datetime, timedelta

FILENAME = "contacts_data.json"

# ─── Validation ───────────────────────────────────────────────────────────────

def validate_phone(phone):
    """Validate phone number format. Returns (is_valid, cleaned_digits)."""
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# ─── File Operations ──────────────────────────────────────────────────────────

def load_from_file():
    """Load contacts from JSON file on startup."""
    try:
        with open(FILENAME, 'r') as f:
            contacts = json.load(f)
        print(f"✅ Loaded {len(contacts)} contact(s) from {FILENAME}")
        return contacts
    except FileNotFoundError:
        print("✅ No existing contacts file found. Starting fresh.")
        return {}
    except json.JSONDecodeError:
        print("⚠️  Contacts file is corrupted. Starting fresh.")
        return {}

def save_to_file(contacts):
    """Save contacts dictionary to JSON file."""
    # Backup existing file before overwriting
    try:
        with open(FILENAME, 'r') as f:
            backup_data = f.read()
        with open(FILENAME + ".bak", 'w') as f:
            f.write(backup_data)
    except FileNotFoundError:
        pass  # No existing file to back up

    with open(FILENAME, 'w') as f:
        json.dump(contacts, f, indent=4)
    print(f"✅ Contacts saved to {FILENAME}")

def export_to_csv(contacts):
    """Export all contacts to a CSV file."""
    if not contacts:
        print("No contacts to export.")
        return

    csv_filename = "contacts_export.csv"
    fieldnames = ['Name', 'Phone', 'Email', 'Address', 'Group', 'Created At']

    with open(csv_filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for name, info in contacts.items():
            writer.writerow({
                'Name':       name,
                'Phone':      info.get('phone', ''),
                'Email':      info.get('email', '') or '',
                'Address':    info.get('address', '') or '',
                'Group':      info.get('group', ''),
                'Created At': info.get('created_at', '')
            })

    print(f"✅ Contacts exported to {csv_filename}")

# ─── Display Helpers ──────────────────────────────────────────────────────────

def display_contact(name, info, index=None):
    """Display a single contact in a formatted block."""
    prefix = f"{index}. " if index else ""
    print(f"\n{prefix}👤 {name}")
    print(f"   📞 {info['phone']}")
    if info.get('email'):
        print(f"   📧 {info['email']}")
    if info.get('address'):
        print(f"   📍 {info['address']}")
    print(f"   👥 {info['group']}")
    print("   " + "-" * 40)

def display_all(contacts):
    """Show all contacts in formatted display."""
    if not contacts:
        print("\nNo contacts found. Add some first!")
        return

    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("=" * 60)
    for i, (name, info) in enumerate(sorted(contacts.items()), 1):
        display_contact(name, info, index=i)

def display_search_results(results, term=""):
    """Display search results in a formatted way."""
    if not results:
        print(f"\nNo contacts found matching '{term}'.")
        return

    print(f"\nFound {len(results)} contact(s) matching '{term}':")
    print("-" * 50)
    for i, (name, info) in enumerate(results.items(), 1):
        display_contact(name, info, index=i)

# ─── CRUD Operations ──────────────────────────────────────────────────────────

def add_contact(contacts):
    """Add a new contact with full validation."""
    print("\n--- ADD NEW CONTACT ---")

    # Name
    while True:
        name = input("Enter contact name: ").strip().title()
        if not name:
            print("Name cannot be empty!")
            continue
        if name in contacts:
            print(f"Contact '{name}' already exists!")
            choice = input("Update instead? (y/n): ").strip().lower()
            if choice == 'y':
                update_contact(contacts, name)
            return contacts
        break

    # Phone
    while True:
        phone = input("Enter phone number: ").strip()
        is_valid, cleaned = validate_phone(phone)
        if is_valid:
            break
        print("Invalid phone number! Please enter 10–15 digits.")

    # Email
    while True:
        email = input("Enter email (optional — press Enter to skip): ").strip()
        if not email or validate_email(email):
            break
        print("Invalid email format!")

    address = input("Enter address (optional): ").strip()

    print("Groups: Friends / Work / Family / Other")
    group = input("Enter group: ").strip().title() or "Other"
    if group not in ("Friends", "Work", "Family", "Other"):
        group = "Other"

    now = datetime.now().isoformat()
    contacts[name] = {
        'phone':      cleaned,
        'email':      email or None,
        'address':    address or None,
        'group':      group,
        'created_at': now,
        'updated_at': now
    }

    print(f"✅ Contact '{name}' added successfully!")
    save_to_file(contacts)
    return contacts

def search_contact(contacts):
    """Search contacts by name (partial, case-insensitive)."""
    print("\n--- SEARCH CONTACTS ---")
    term = input("Enter name to search: ").strip()
    if not term:
        print("Search term cannot be empty.")
        return

    results = {
        name: info
        for name, info in contacts.items()
        if term.lower() in name.lower()
    }
    display_search_results(results, term)

def search_by_phone(contacts):
    """Search contacts by phone number."""
    print("\n--- SEARCH BY PHONE ---")
    phone = input("Enter phone number to search: ").strip()
    digits = re.sub(r'\D', '', phone)

    results = {
        name: info
        for name, info in contacts.items()
        if digits in info.get('phone', '')
    }
    display_search_results(results, phone)

def update_contact(contacts, name=None):
    """Update an existing contact's information."""
    print("\n--- UPDATE CONTACT ---")

    if name is None:
        name = input("Enter the name of the contact to update: ").strip().title()

    if name not in contacts:
        print(f"Contact '{name}' not found.")
        return contacts

    info = contacts[name]
    display_contact(name, info)
    print("\nLeave blank to keep current value.")

    # Phone
    new_phone = input(f"New phone [{info['phone']}]: ").strip()
    if new_phone:
        ok, cleaned = validate_phone(new_phone)
        if ok:
            info['phone'] = cleaned
        else:
            print("Invalid phone — keeping existing.")

    # Email
    current_email = info.get('email', '')
    new_email = input(f"New email [{current_email or 'none'}]: ").strip()
    if new_email:
        if validate_email(new_email):
            info['email'] = new_email
        else:
            print("Invalid email — keeping existing.")

    # Address
    current_addr = info.get('address', '')
    new_addr = input(f"New address [{current_addr or 'none'}]: ").strip()
    if new_addr:
        info['address'] = new_addr

    # Group
    current_group = info.get('group', 'Other')
    print("Groups: Friends / Work / Family / Other")
    new_group = input(f"New group [{current_group}]: ").strip().title()
    if new_group in ("Friends", "Work", "Family", "Other"):
        info['group'] = new_group

    info['updated_at'] = datetime.now().isoformat()
    contacts[name] = info
    print(f"✅ Contact '{name}' updated successfully!")
    save_to_file(contacts)
    return contacts

def delete_contact(contacts):
    """Delete a contact with confirmation."""
    print("\n--- DELETE CONTACT ---")
    name = input("Enter the name of the contact to delete: ").strip().title()

    if name not in contacts:
        print(f"Contact '{name}' not found.")
        return contacts

    display_contact(name, contacts[name])
    confirm = input(f"Are you sure you want to delete '{name}'? (yes/no): ").strip().lower()
    if confirm == 'yes':
        del contacts[name]
        print(f"✅ Contact '{name}' deleted.")
        save_to_file(contacts)
    else:
        print("Deletion cancelled.")

    return contacts

# ─── Statistics ───────────────────────────────────────────────────────────────

def show_statistics(contacts):
    """Display statistics about the contact list."""
    print("\n--- CONTACT STATISTICS ---")

    if not contacts:
        print("No contacts yet.")
        return

    total = len(contacts)
    print(f"Total Contacts: {total}")

    # By group
    groups = {}
    for info in contacts.values():
        g = info.get('group', 'Other')
        groups[g] = groups.get(g, 0) + 1

    print("\nContacts by Group:")
    for group, count in sorted(groups.items()):
        print(f"  {group}: {count} contact(s)")

    # Recently updated (last 7 days)
    cutoff = datetime.now() - timedelta(days=7)
    recent = sum(
        1 for info in contacts.values()
        if info.get('updated_at') and datetime.fromisoformat(info['updated_at']) > cutoff
    )
    print(f"\nRecently Updated (last 7 days): {recent}")

# ─── Menu ─────────────────────────────────────────────────────────────────────

def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 30)
    print("          MAIN MENU")
    print("=" * 30)
    print("1. Add New Contact")
    print("2. Search Contact (by name)")
    print("3. Search Contact (by phone)")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. View All Contacts")
    print("7. Export to CSV")
    print("8. View Statistics")
    print("9. Exit")
    print("=" * 30)

def get_menu_choice():
    """Get and validate menu input."""
    while True:
        choice = input("Enter your choice (1-9): ").strip()
        if choice in [str(i) for i in range(1, 10)]:
            return choice
        print("Invalid choice. Please enter a number from 1 to 9.")

# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("=" * 50)
    print("      CONTACT MANAGEMENT SYSTEM")
    print("=" * 50)

    contacts = load_from_file()

    actions = {
        '1': lambda: add_contact(contacts),
        '2': lambda: search_contact(contacts),
        '3': lambda: search_by_phone(contacts),
        '4': lambda: update_contact(contacts),
        '5': lambda: delete_contact(contacts),
        '6': lambda: display_all(contacts),
        '7': lambda: export_to_csv(contacts),
        '8': lambda: show_statistics(contacts),
    }

    while True:
        show_menu()
        choice = get_menu_choice()

        if choice == '9':
            save_to_file(contacts)
            print("\n" + "=" * 50)
            print("  Thank you for using Contact Management System!")
            print("=" * 50)
            break

        result = actions[choice]()
        # Some functions return updated contacts dict
        if isinstance(result, dict):
            contacts = result

if __name__ == "__main__":
    main()
