import sqlite3

def book():
    conn1 = sqlite3.connect("mail.db")
    conn2 = sqlite3.connect("phones.db")
    
    cursor1 = conn1.cursor()
    cursor2 = conn2.cursor()

    cursor1.execute('''
        CREATE TABLE IF NOT EXISTS mailbook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            firstname TEXT NOT NULL,
            lastname TEXT NOT NULL,
            mail TEXT NOT NULL
        )
    ''')

    cursor2.execute('''
        CREATE TABLE IF NOT EXISTS phonebook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            firstname TEXT NOT NULL,
            lastname TEXT NOT NULL,
            phonenum TEXT NOT NULL
        )
    ''')
    
    while True:
        n = int(input("Hello! What we are doing? \n 1. Write new contact \n 2. Find contact \n 3. Delete contact \n  4. Exit \n Your choice: "))
        
        if n == 1:
            n2 = int(input("Great! What do you want to write? \n 1. Phone number \n 2. Email \n Your choice: "))
            
            if n2 == 1: 
                phoneFirstName = input("OK. Write first name of new contact: ")
                phoneLastName = input("Good. Now write last name of a contact: ")
                phonenumber = input("Finally, write phone number of your contact: ")

                cursor2.execute("INSERT INTO phonebook (firstname, lastname, phonenum) VALUES (?, ?, ?)", 
                                (phoneFirstName, phoneLastName, phonenumber))
                conn2.commit()
            
            elif n2 == 2:
                mailFirstName = input("OK. Write first name of new contact: ")
                mailLastName = input("Good. Now write last name of a contact: ")
                mail = input("Finally, write email of your contact: ")

                cursor1.execute("INSERT INTO mailbook (firstname, lastname, mail) VALUES (?, ?, ?)", 
                                (mailFirstName, mailLastName, mail))
                conn1.commit()

            else:
                print("Sorry, but your input is incorrect. Breaking...")
                break

        elif n == 2:
            n3 = int(input("Great! What book do you want to search? \n 1. Phonebook \n 2. Emailbook \n Your choice: "))
            
            if n3 == 1:
                cryterium = int(input("By what criterion will we search our phonebook? \n 1. First name \n 2. Last name \n 3. Phone number\n Your choice: "))
                if cryterium == 1:
                    searchCryt, search = "firstname", input("Write desired first name: ")
                elif cryterium == 2:
                    searchCryt, search = "lastname", input("Write desired last name: ")
                elif cryterium == 3:
                    searchCryt, search = "phonenum", input("Write desired phone number: ")
                else:
                    print("Incorrect input. Breaking...")
                    break

                cursor2.execute(f"SELECT * FROM phonebook WHERE {searchCryt} LIKE ?", ('%' + search + '%',))
                for row in cursor2.fetchall():
                    print(row)
            
            elif n3 == 2:
                cryterium = int(input("By what criterion will we search our mailbook? \n 1. First name \n 2. Last name \n 3. Email\n Your choice:"))
                if cryterium == 1:
                    searchCryt, search = "firstname", input("Write desired first name: ")
                elif cryterium == 2:
                    searchCryt, search = "lastname", input("Write desired last name: ")
                elif cryterium == 3:
                    searchCryt, search = "mail", input("Write desired email: ")
                else:
                    print("Incorrect input. Breaking...")
                    break

                cursor1.execute(f"SELECT * FROM mailbook WHERE {searchCryt} LIKE ?", ('%' + search + '%',))
                for row in cursor1.fetchall():
                    print(row)
        elif n == 4:
            n4 = int(input("From which book do you want to delete? \n 1. Phonebook \n 2. Mailbook \n Your choice: "))

            if n4 == 1:
                cryterium = int(input("Delete by: \n 1. First name \n 2. Last name \n 3. Phone number\n"))
                if cryterium == 1:
                    searchCryt, search = "firstname", input("Enter first name to delete: ")
                elif cryterium == 2:
                    searchCryt, search = "lastname", input("Enter last name to delete: ")
                elif cryterium == 3:
                    searchCryt, search = "phonenum", input("Enter phone number to delete: ")
                else:
                    print("Incorrect input. Breaking...")
                    break

                cursor2.execute(f"DELETE FROM phonebook WHERE {searchCryt} = ?", (search,))
                conn2.commit()
                print("Contact deleted from phonebook.")

            elif n4 == 2:
                cryterium = int(input("Delete by: \n 1. First name \n 2. Last name \n 3. Email\n"))
                if cryterium == 1:
                    searchCryt, search = "firstname", input("Enter first name to delete: ")
                elif cryterium == 2:
                    searchCryt, search = "lastname", input("Enter last name to delete: ")
                elif cryterium == 3:
                    searchCryt, search = "mail", input("Enter email to delete: ")
                else:
                    print("Incorrect input. Breaking...")
                    break

                cursor1.execute(f"DELETE FROM mailbook WHERE {searchCryt} = ?", (search,))
                conn1.commit()
                print("Contact deleted from mailbook.")

        elif n == 4:
            print("Exiting...")
            break

book()