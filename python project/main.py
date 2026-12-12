
import booking

while True:
    print("\n===== SPORTS COURT WAITING LIST =====")
    print("1. Join Waiting List")
    print("2. Show My Position")
    print("3. Cancel Booking")
    print("4. Show Waiting List")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            booking.join_waiting_list()

        elif choice == 2:
            booking.show_my_position()

        elif choice == 3:
            booking.cancel_booking()

        elif choice == 4:
            booking.show_waiting_list()

        elif choice == 5:
            print("Thank you for using Sports Court Booking!")
            break

        else:
            print("Invalid choice. Enter a number from 1 to 5.")

    except ValueError:
        print("Invalid input. Please enter a number.")
