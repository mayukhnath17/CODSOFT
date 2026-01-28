"""
Task 5: Contact Book
A contact management system to store and manage contact information.
"""

import json
import os
from datetime import datetime

class ContactBook:
    def __init__(self, filename='contacts.json'):
        self.filename = filename
        self.contacts = self.load_contacts()
    
    def load_contacts(self):
        """Load contacts from JSON file if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []
    
    def save_contacts(self):
        """Save contacts to JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.contacts, f, indent=2)
    
    def add_contact(self, name, phone, email="", address=""):
        """Add a new contact to the contact book."""
        # Check if contact with same phone number already exists
        for contact in self.contacts:
            if contact['phone'] == phone:
                print(f"✗ Contact with phone number {phone} already exists!")
                return False
        
        contact = {
            'id': len(self.contacts) + 1,
            'name': name,
            'phone': phone,
            'email': email,
            'address': address,
            'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        self.contacts.append(contact)
        self.save_contacts()
        print(f"✓ Contact '{name}' added successfully!")
        return True
    
    def view_contacts(self):
        """Display all contacts in the contact book."""
        if not self.contacts:
            print("\nNo contacts in your contact book!")
            return
        
        print("\n" + "="*80)
        print("CONTACT LIST")
        print("="*80)
        print(f"{'ID':<5} {'Name':<20} {'Phone':<15} {'Email':<25}")
        print("-"*80)
        for contact in self.contacts:
            print(f"{contact['id']:<5} {contact['name']:<20} {contact['phone']:<15} {contact['email']:<25}")
        print("="*80)
    
    def view_contact_details(self, contact_id):
        """Display detailed information of a specific contact."""
        for contact in self.contacts:
            if contact['id'] == contact_id:
                print("\n" + "="*60)
                print("CONTACT DETAILS")
                print("="*60)
                print(f"ID:      {contact['id']}")
                print(f"Name:    {contact['name']}")
                print(f"Phone:   {contact['phone']}")
                print(f"Email:   {contact['email'] if contact['email'] else 'N/A'}")
                print(f"Address: {contact['address'] if contact['address'] else 'N/A'}")
                print(f"Added:   {contact['created_at']}")
                print("="*60)
                return
        print(f"✗ Contact with ID {contact_id} not found!")
    
    def search_contact(self, query):
        """Search for contacts by name or phone number."""
        query = query.lower().strip()
        results = []
        
        for contact in self.contacts:
            if (query in contact['name'].lower() or 
                query in contact['phone'] or
                query in contact['email'].lower()):
                results.append(contact)
        
        if not results:
            print(f"\nNo contacts found matching '{query}'")
            return
        
        print(f"\n{'='*80}")
        print(f"SEARCH RESULTS FOR '{query}'")
        print("="*80)
        print(f"{'ID':<5} {'Name':<20} {'Phone':<15} {'Email':<25}")
        print("-"*80)
        for contact in results:
            print(f"{contact['id']:<5} {contact['name']:<20} {contact['phone']:<15} {contact['email']:<25}")
        print("="*80)
    
    def update_contact(self, contact_id):
        """Update contact details."""
        for contact in self.contacts:
            if contact['id'] == contact_id:
                print(f"\nUpdating contact: {contact['name']}")
                print("(Press Enter to keep current value)")
                
                name = input(f"Name [{contact['name']}]: ").strip()
                if name:
                    contact['name'] = name
                
                phone = input(f"Phone [{contact['phone']}]: ").strip()
                if phone:
                    # Check if phone number already exists for another contact
                    phone_exists = any(c['phone'] == phone and c['id'] != contact_id 
                                     for c in self.contacts)
                    if phone_exists:
                        print(f"✗ Phone number {phone} already exists for another contact!")
                        return False
                    contact['phone'] = phone
                
                email = input(f"Email [{contact['email']}]: ").strip()
                if email:
                    contact['email'] = email
                
                address = input(f"Address [{contact['address']}]: ").strip()
                if address:
                    contact['address'] = address
                
                self.save_contacts()
                print(f"✓ Contact updated successfully!")
                return True
        
        print(f"✗ Contact with ID {contact_id} not found!")
        return False
    
    def delete_contact(self, contact_id):
        """Delete a contact from the contact book."""
        for i, contact in enumerate(self.contacts):
            if contact['id'] == contact_id:
                deleted = self.contacts.pop(i)
                # Reassign IDs
                for j, c in enumerate(self.contacts):
                    c['id'] = j + 1
                self.save_contacts()
                print(f"✓ Contact '{deleted['name']}' deleted successfully!")
                return True
        
        print(f"✗ Contact with ID {contact_id} not found!")
        return False

def get_input(prompt, required=True):
    """Get input from user with optional requirement."""
    while True:
        value = input(prompt).strip()
        if value or not required:
            return value
        print("✗ This field is required!")

def main():
    contact_book = ContactBook()
    
    while True:
        print("\n" + "="*60)
        print("CONTACT BOOK APPLICATION")
        print("="*60)
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. View Contact Details")
        print("4. Search Contact")
        print("5. Update Contact")
        print("6. Delete Contact")
        print("7. Exit")
        print("="*60)
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            print("\nAdd New Contact")
            print("-"*60)
            name = get_input("Name: ", required=True)
            phone = get_input("Phone: ", required=True)
            email = get_input("Email: ", required=False)
            address = get_input("Address: ", required=False)
            contact_book.add_contact(name, phone, email, address)
        
        elif choice == '2':
            contact_book.view_contacts()
        
        elif choice == '3':
            contact_book.view_contacts()
            try:
                contact_id = int(input("\nEnter contact ID to view details: ").strip())
                contact_book.view_contact_details(contact_id)
            except ValueError:
                print("✗ Invalid contact ID!")
        
        elif choice == '4':
            query = input("\nEnter name, phone, or email to search: ").strip()
            if query:
                contact_book.search_contact(query)
            else:
                print("✗ Search query cannot be empty!")
        
        elif choice == '5':
            contact_book.view_contacts()
            try:
                contact_id = int(input("\nEnter contact ID to update: ").strip())
                contact_book.update_contact(contact_id)
            except ValueError:
                print("✗ Invalid contact ID!")
        
        elif choice == '6':
            contact_book.view_contacts()
            try:
                contact_id = int(input("\nEnter contact ID to delete: ").strip())
                confirm = input(f"Are you sure you want to delete contact {contact_id}? (yes/no): ").strip().lower()
                if confirm == 'yes':
                    contact_book.delete_contact(contact_id)
                else:
                    print("Deletion cancelled.")
            except ValueError:
                print("✗ Invalid contact ID!")
        
        elif choice == '7':
            print("\nThank you for using the Contact Book Application!")
            break
        
        else:
            print("✗ Invalid choice! Please enter a number between 1-7.")

if __name__ == "__main__":
    main()
