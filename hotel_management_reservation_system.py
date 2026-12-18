#                 Hotel Reservation Management System


# importing time
import time


# data of rooms
rooms = {
    101:{"type":"single","price":3000,"booked":"False"},
    102:{"type":"double","price":8000,"booked":"False"},
    103:{"type":"VIP double","price":10000,"booked":"False"}, 
    201:{"type":"VIP single","price":5000,"booked":"False"}    
}

# to get each reservation in a dictionary
reservation =[]


#function
def get_number(message):
    #(keep asking until user enters a whole number)
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a valid number.")



def show_rooms():
    print("\n Room  Price/Night  Status")
    print("-" * 38)

    for number in rooms:
        room = rooms[number]
        if room["booked"]:
            status = "Booked"
        else:
            status = "Avaliable"
            num = str(number).ljust(6)
            kind = room["type"].ljust(9)
            price =("$" + str(room[price])).ljust(12)

            print(num, kind , price , status)


# reserving a room
def find_reservation(room_number):
    for position, item in enumerate(reservation):
        if item["rooms"] == room_number:
            return position
        return -1


# booking of room
def book_room():
    show_rooms()
    room_number = get_number("\n Enter room number for booking: ")

    if room_number not in rooms:
        print("Room number does not exists.")
        return
    if rooms[room_number]['booked']:
        print("Sorry, The room is already booked.")
        return


    # guest details
    guest = input("Enter guest name: ")
    nights= get_number("Enter the number of nights you want to stay: ")
    if nights <=0:
        print("Night must be atleast one.")
        return


    # adding meal details
    print("\nmeal choice")
    print("1. No Meal")
    print("2. Breakfast (+$10 per night)")
    print("3. Full board (+$25 per night)")
    meal_choice= input("choose (1-3): ")

    match meal_choice:
        case "1":
            meal = " No Meal"
            meal_cost = 0
        case "2":
            meal = "Breakfast"
            meal_cost = 10
        case "3":
            meal = "Full Board"
            meal_cost = 25
        case _:
            print("Invalid meal choice, Booking cancelled.")
            return


    # at what time room is booked
    total = (rooms[room_number]["price"] + meal_cost)*nights
    print("\nProcessing your booking")
    time.sleep(5)     # wait 5 seconds
    booking_time = time.strftime("%d-%m-%Y %H:%M:%S")



    # showing booking details
    reservation ={
        "Room":room_number,
        "Guest": guest,
        "Nights":nights,
        "Meal":meal,
        "Total":total,
        "time":booking_time
    }

    reservation.append(reservation)
    rooms[room_number]["booked"]=True

    print("Booking Confirmed.Looking forward to welcome you.")
    print(f"Guest : {guest} | Room : {room_number} | Total : {total}")
    print("Booking on:", booking_time)


# showing reservation
def show_reservation():
    if len(reservation)==0:
        print("\nNo reservation yet")
        return
    print("\n--- All Reservations ---")
    for item in reservation:
        print(f'Room {item["room"]} | {item["guest"]} | {item["nights"]}night(s) |'
              f'{item["meal"]} | {item["total"]} | {item["time"]}')



# checking out details
def check_out():
    room_number = get_number("Enter room number to check out")
    position = find_reservation(room_number)

    if position == -1:
        print(" No reservation found for this room.")
        return

     # total bill
    item = reservation[position]
    print("\n ---- BILL ----")   
    print("Guest:",item["guest"])
    print("Room:",item["room"])
    print("Nights stayed:",item["nights"])
    print("Meal plan:",item["meal"])
    print("Total amount to pay $:",item["total"])
    print("Checkout time:",item.strftime["%d-%m-%Y %H:%M:%S"])



    # after checkout marking that room as not reserved or booked
    reservation.pop(position)
    rooms[room_number]["booked"]= False
    print("Reservation Cancelled")


# all data entered
# now the ain program begins

print("========= WELCOME TO REGENCY HOTEL ==========")
print("Today:", time.strftime("%A, %d %B %Y"))


while True:
    print("\n1. Show rooms")
    print("2. Book a room")
    print("3. Show reservations")
    print("4. Check out (bill)")
    print("5. Cancel reservation")
    print("6. Exit")
    choice = input("Choose (1-6): ")

    match choice:
        case "1":
            show_rooms()
        case "2":
            book_room()
        case "3":
            show_reservation()
        case "4":
            check_out()
        case "5":
            cancel_reservation()
        case "6":
            print("Goodbye!")
            break
        case _:
            print("Invalid choice.")