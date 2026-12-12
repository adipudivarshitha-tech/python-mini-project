
import json
import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "data.json")


def default_data():
    return {
        "courts": {
            "Court 1": "Arjun",
            "Court 2": "Rahul",
            "Court 3": "Sneha"
        },
        "waiting_list": [
            "Priya", "Kiran", "Divya", "Ravi", "Anu",
            "Varun", "Meena", "Sai", "Teja", "Nisha"
        ]
    }


def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid data format")

        if not isinstance(data.get("courts"), dict):
            raise ValueError("Invalid court data")

        if not isinstance(data.get("waiting_list"), list):
            raise ValueError("Invalid waiting list")

        return data

    except FileNotFoundError:
        data = default_data()
        save_data(data)
        return data

    except (json.JSONDecodeError, ValueError):
        print("Data file is damaged. Loading sample data.")
        return default_data()

    except OSError:
        print("Unable to read the data file.")
        return default_data()


def save_data(data):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
        return True

    except OSError:
        print("Unable to save data.")
        return False


# Feature 1: Join Waiting List
def join_waiting_list():
    data = load_data()

    name = input("Enter your name: ").strip()

    if not name or not name.replace(" ", "").isalpha():
        print("Please enter a valid name.")
        return

    for person in data["waiting_list"]:
        if person.lower() == name.lower():
            print("You are already in the waiting list.")
            return

    for court, person in data["courts"].items():
        if person and person.lower() == name.lower():
            print("You already have a court booking.")
            return

    # Check for a free court
    for court, person in data["courts"].items():
        if person is None:
            data["courts"][court] = name
            if save_data(data):
                print(name, "has been assigned", court)
            return

    # All courts are occupied
    data["waiting_list"].append(name)

    if save_data(data):
        print("You have joined the waiting list.")
        print("Your position is:", len(data["waiting_list"]))


# Feature 2: Show My Position
def show_my_position():
    data = load_data()

    name = input("Enter your name: ").strip()

    for position, person in enumerate(data["waiting_list"], start=1):
        if person.lower() == name.lower():
            print("Your waiting list position is:", position)
            return

    for court, person in data["courts"].items():
        if person and person.lower() == name.lower():
            print("You already have a booking in", court)
            return

    print("Name not found in the waiting list.")


# Feature 3: Cancellation and Court Assignment
def cancel_booking():
    data = load_data()

    print("\nOccupied Courts:")

    occupied = []
    for court, person in data["courts"].items():
        if person:
            occupied.append(court)
            print(court, "-", person)

    if not occupied:
        print("No occupied courts.")
        return

    try:
        choice = int(input("Enter court number to cancel (1, 2, 3): "))

        if choice < 1 or choice > len(data["courts"]):
            print("Invalid court number.")
            return

        court = "Court " + str(choice)

        if court not in data["courts"] or data["courts"][court] is None:
            print("This court is already free.")
            return

        old_person = data["courts"][court]
        data["courts"][court] = None

        print("Booking cancelled for", old_person)

        if data["waiting_list"]:
            next_person = data["waiting_list"].pop(0)
            data["courts"][court] = next_person
            print("Next person:", next_person)
            print(next_person, "has been assigned", court)
        else:
            print("No one is waiting. Court is now free.")

        save_data(data)

    except ValueError:
        print("Please enter a valid court number.")


# Feature 4: Show Waiting List
def show_waiting_list():
    data = load_data()

    print("\n----- WAITING LIST -----")

    if not data["waiting_list"]:
        print("Waiting list is empty.")
        return

    for position, person in enumerate(data["waiting_list"], start=1):
        print(position, ".", person)

    print("------------------------")
