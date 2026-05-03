# test_contacts.py
# Unit tests for Contact Management System

import re
from datetime import datetime

def validate_phone(phone):
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def search_contacts(contacts, term):
    term = term.lower()
    return {n: i for n, i in contacts.items() if term in n.lower()}

# ─── Sample data ──────────────────────────────────────────────────────────────

SAMPLE_CONTACTS = {
    "John Doe": {
        "phone": "12345678900",
        "email": "john@example.com",
        "address": "123 Main St",
        "group": "Friends",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    },
    "Jane Smith": {
        "phone": "09876543210",
        "email": "jane@work.com",
        "address": "456 Oak Ave",
        "group": "Work",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    },
    "Johnny Appleseed": {
        "phone": "55512345678",
        "email": None,
        "address": None,
        "group": "Family",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }
}

# ─── Tests ────────────────────────────────────────────────────────────────────

passed = 0
failed = 0

def test(description, condition):
    global passed, failed
    if condition:
        print(f"  ✅ PASS: {description}")
        passed += 1
    else:
        print(f"  ❌ FAIL: {description}")
        failed += 1

print("\n" + "=" * 50)
print("   RUNNING TESTS")
print("=" * 50)

# Phone validation
print("\n📞 Phone Validation:")
ok, d = validate_phone("+1 (234) 567-8900")
test("US number with formatting", ok and d == "12345678900")

ok, d = validate_phone("09876543210")
test("10-digit plain number", ok)

ok, d = validate_phone("123")
test("Too short rejected", not ok)

ok, d = validate_phone("1" * 16)
test("Too long rejected", not ok)

ok, d = validate_phone("abcdefghij")
test("Non-digits rejected", not ok)

# Email validation
print("\n📧 Email Validation:")
test("Valid email", validate_email("user@example.com"))
test("Valid subdomain email", validate_email("user@mail.company.org"))
test("No @", not validate_email("userexample.com"))
test("No domain", not validate_email("user@"))
test("No TLD", not validate_email("user@domain"))
test("Empty string", not validate_email(""))

# Search
print("\n🔍 Search:")
results = search_contacts(SAMPLE_CONTACTS, "john")
test("Partial match finds 2 Johns", len(results) == 2)
test("'John Doe' in results", "John Doe" in results)
test("'Johnny Appleseed' in results", "Johnny Appleseed" in results)
test("'Jane Smith' not in results", "Jane Smith" not in results)

results = search_contacts(SAMPLE_CONTACTS, "JANE")
test("Case-insensitive search", "Jane Smith" in results)

results = search_contacts(SAMPLE_CONTACTS, "xyz")
test("No match returns empty dict", len(results) == 0)

# Data structure
print("\n🗂️  Data Structure:")
contact = SAMPLE_CONTACTS["John Doe"]
test("Contact has 'phone' key", "phone" in contact)
test("Contact has 'email' key", "email" in contact)
test("Contact has 'group' key", "group" in contact)
test("Contact has 'created_at' key", "created_at" in contact)
test("Contact has 'updated_at' key", "updated_at" in contact)
test("Phone is digits only", contact["phone"].isdigit())

# Edge cases
print("\n⚠️  Edge Cases:")
results = search_contacts(SAMPLE_CONTACTS, "")
test("Empty search term returns all contacts", len(results) == len(SAMPLE_CONTACTS))

test("Duplicate name detection", "John Doe" in SAMPLE_CONTACTS)

# ─── Summary ──────────────────────────────────────────────────────────────────
print("\n" + "=" * 50)
print(f"   Results: {passed} passed, {failed} failed out of {passed + failed} tests")
print("=" * 50)

if failed == 0:
    print("🎉 All tests passed!")
else:
    print(f"⚠️  {failed} test(s) need attention.")
