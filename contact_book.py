
contacts = []

while True:

    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    # Add Contact
    if choice == "1":

        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        contacts.append(contact)

        print("Contact added successfully!")

    # View Contacts
    elif choice == "2":

        if len(contacts) == 0:
            print("No contacts available!")

        else:
            print("\n===== CONTACT LIST =====")

            for contact in contacts:
                print("\nName:", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])
                print("Address:", contact["address"])

    # Search Contact
    elif choice == "3":

        search = input("Enter name or phone number: ")
        found = False

        for contact in contacts:

            if search.lower() == contact["name"].lower() or search == contact["phone"]:

                print("\nContact Found!")
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])
                print("Address:", contact["address"])

                found = True

        if found == False:
            print("Contact not found!")

    # Update Contact
    elif choice == "4":

        search = input("Enter name or phone number: ")
        found = False

        for contact in contacts:

            if search.lower() == contact["name"].lower() or search == contact["phone"]:

                print("Enter new details:")

                contact["name"] = input("New name: ")
                contact["phone"] = input("New phone: ")
                contact["email"] = input("New email: ")
                contact["address"] = input("New address: ")

                print("Contact updated successfully!")
                found = True
                break

        if found == False:
            print("Contact not found!")

    # Delete Contact
    elif choice == "5":

        search = input("Enter name or phone number: ")
        found = False

        for contact in contacts:

            if search.lower() == contact["name"].lower() or search == contact["phone"]:

                contacts.remove(contact)
                print("Contact deleted successfully!")
                found = True
                break

        if found == False:
            print("Contact not found!")

    # Exit
    elif choice == "6":

        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please try again.")
