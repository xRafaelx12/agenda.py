from os import name
from sqlite3.dbapi2 import IntegrityError


class contact:

    def __init__(self,id,name,phone_number,email):
        self.id=id
        self.name=name
        self.phone_number=phone_number
        self.email=email



contacts=[]


def create_contact():  # function to create a new conctact 

    id= int(input("enter the id of the conctact you would like to add:"))
    name=input("enter the name of the contact:")
    phone_number=int(input("enter the phone number:"))
    email=input("enter the email of the conctact:")

    contacts.append(contact(id,name,phone_number,email))



def show_contact_data():

    counter_of_contacts=1
    print("lista de conctactos")
    for contact in contacts:
        print("-"*50)
        print(f"los valores del conctacto numero :{counter_of_contacts}")
        print(f"id of the contact is :{contact.id}")
        print(f"name of the contact is: {contact.name}")
        print(f"the phone number of the conctact is :{contact.phone_number}")
        print(f"the email is :{contact.id}")
        counter_of_contacts+=1
        print("-"*50)


def look_for_a_contact():


    to_look_for=input("enter the name or the number phone that you would like to search: ")
    
    if to_look_for.isdigit():

        to_look_for = int(to_look_for)
        print(f"La variable ahora es un entero")


    for contact in contacts:

        if contact.name==to_look_for or contact.phone_number==to_look_for:
            print("la informacion del conctacto:")
            print("-"*50)
            print(f"id of the contact is :{contact.id}")
            print(f"name of the contact is :{contact.name}")
            print(f"the phone number of the conctact is :{contact.phone_number}")
            print("-"*50)



def edit_conctact_information():

    id_of_the_contact=int(input("enter the id of the contact than you woul like to change"))

    for contact in contacts:

        if contact.id==id_of_the_contact:
            print("select an option of what you would like to do")
            print("press 1 to change name ")
            print("press 2 to change phone number ")
            print("press 3 to change email  ")
            option=int(input("ingrese la opcion seleccionada"))

            if option==1:
                new_name=input("enter the new name :")
                contact.name=new_name
                print("✅ Name updated successfully!")

            elif option==2:
                new_phone=input("enter the new phone number: ")
                contact.phone_number=new_phone
                print("✅ Phone number updated successfully!")

            elif option==3:
                new_email=input("enter the new email: ")
                contact.email=new_email
                print("✅ Email updated successfully!")

            else:
                print("❌ Invalid option. Please select 1, 2, or 3.")

            return  # Exit the function after updating

    print("❌ Contact not found with that ID.")


def delete_contact():

    id_to_delate=int(input("enter the the id of the contact than you would like to delete "))

    for contact in contacts:
        if contact.id==id_to_delate:

            contacts.remove(contact)
            print("print contact delete")
            return
    
    print("the id dosent exists")




if __name__== "__main__":

    print("="*50)
    print("    WELCOME TO YOUR AGENDA")
    print("="*50)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Create new contact")
        print("2. Show all contacts")
        print("3. Search for a contact")
        print("4. Edit contact information")
        print("5. Delete contact")
        print("6. Exit")
        print("-"*30)
        
        try:
            option = int(input("Enter your choice (1-6): "))
            
            if option == 1:
                print("\n--- CREATING NEW CONTACT ---")
                create_contact()
                
            elif option == 2:
                print("\n--- SHOWING ALL CONTACTS ---")
                show_contact_data()
                
            elif option == 3:
                print("\n--- SEARCHING FOR CONTACT ---")
                look_for_a_contact()
                
            elif option == 4:
                print("\n--- EDITING CONTACT ---")
                edit_conctact_information()
                
            elif option == 5:
                print("\n--- DELETING CONTACT ---")
                delete_contact()
                
            elif option == 6:
                print("\nThank you for using the agenda!")
                print("Goodbye! 👋")
                break
                
            else:
                print("❌ Invalid option. Please choose between 1-6.")
                
        except ValueError:
            print("❌ Please enter a valid number.")
        
        input("\nPress Enter to continue...")

