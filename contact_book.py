#                           contact book

name = input("Enter your name: ")
project_name = "Contact Book"

print("Hello",name,"Welcome to",project_name.title())


contact_book={}
while True:
        print("\n--- choice Manager ---")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Del Contact")
        print("4. View All Contact")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

    #to add contact
        if choice == "1":
            name = input("enter name: ")
            phone=int(input("enter phone number: "))
            if name in contact_book:
                print ("name is in contact_book")
            else:
                contact_book[name]=phone
                print ("contact added sucessfully")


    #to update the contact
        elif choice =="2":
                name= input("enter name: ")
                phone=int(input("enter phone number: "))
                
                if name in contact_book:
                    contact_book[name] = phone
                    print("name updated sucessfully")
                else:
                    print("contact already exists in contact_book")


    #to del contact
        elif choice == "3":
                name= input("enter  name: ")

                if name in contact_book:
                    del contact_book[name]
                    print ("contact deleted sucessfully")
                else:
                    print ("contact not found")  


    #view all contacts
        elif choice == "4":
                if len(contact_book) == 0:
                    print("No contact available in contact_book.")
                else:
                    print("choice List:")
                    print(contact_book)



    #to exit
        elif choice == "5":
            print("Exiting choice Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-5.")  