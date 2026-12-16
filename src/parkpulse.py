
ride_name = "Sky Loop"
max_capacity = 24
current_riders = 20
is_open = True

def calculate_utilization(riders: int, capacity: int) -> int:
    '''
    Parameters: riders (int), capacity (int)
    Returns the current utilization of a ride by dividing current riders by current capacity. 
    Return Type: Current Utilization (int)
    '''
    if type(riders) != int or type(capacity) != int:
        return None
    return riders / capacity


utilization = calculate_utilization(current_riders, max_capacity)

print(f"Ride: {ride_name}")
print(f"Open: {is_open}")
print(f"Capacity used: {current_riders}/{max_capacity}")
print(f"Utilization: {utilization:.2%}")

sky_loop_min_height = 48
adult_base_price = 60.00


def check_ride_eligibility(visitor_height, minimum_height):
    if visitor_height is None or minimum_height is None:
        return None
    if visitor_height <= 0 or minimum_height <= 0:
        return None
    if visitor_height >= minimum_height:
        return True
    return False


def calculate_ticket_price(ticket_type, base_price):
    if base_price is None or base_price <= 0:
        return None

    if ticket_type == "adult":
        return base_price
    elif ticket_type == "child":
        return base_price * 0.5
    elif ticket_type == "senior":
        return base_price * 0.75
    else:
        return None


def check_capacity(current_riders, max_capacity):
    if max_capacity is None or max_capacity <= 0:
        return None
    if current_riders is None or current_riders < 0:
        return None
    if current_riders > max_capacity:
        return None

    if current_riders == max_capacity:
        return "full"
    if calculate_utilization(current_riders, max_capacity) >= 0.8:
        return "near capacity"
    return "available"


capacity_status = check_capacity(current_riders, max_capacity)
adult_price = calculate_ticket_price("adult", adult_base_price)
eligible_at_min = check_ride_eligibility(48, sky_loop_min_height)

print(f"Capacity status: {capacity_status}")
print(f"Adult ticket: ${adult_price:.2f}")
print(f"Eligible at 48 inches: {eligible_at_min}")


minutes_per_cycle = 5


def get_menu_choice():
    choice = input("Choose an option (1-5): ").strip()


    if len(choice) == 1 and choice in "12345":
        return choice

    print("Please enter a number from 1 to 5.")
    return None


def get_yes_no(prompt):
    answer = input(prompt).strip().lower()

    if answer == "y" or answer == "yes":
        return True
    if answer == "n" or answer == "no":
        return False

    print("Please answer Y or N.")
    return None


def get_numeric_input(prompt):
    for attempt in range(3):
        entry = input(prompt).strip()
        if entry.isdigit():
            return int(entry)
        print("Please enter a whole number (0 or more).")

    print("Too many invalid entries.")
    return None


def run_menu():
    while True:
        print()
        print("ParkPulse — Sky Loop")
        print("1. Show attraction summary")
        print("2. Check ride eligibility")
        print("3. Price a ticket")
        print("4. Simulate the queue")
        print("5. Exit")

        choice = get_menu_choice()
        if choice is None:
            continue

        if choice == "1":
            display_attraction_summary()
        elif choice == "2":
            height = get_numeric_input("Visitor height in inches: ")
            if height is None:
                continue
            eligible = check_ride_eligibility(height, sky_loop_min_height)
            if eligible is None:
                print("Height must be more than 0 inches.")
            elif eligible:
                print("Eligible to ride Sky Loop.")
            else:
                print("Not tall enough: Sky Loop requires 48 inches.")
        elif choice == "3":
            ticket_type = input("Ticket type (adult/child/senior): ")
            ticket_type = ticket_type.strip().lower()
            price = calculate_ticket_price(ticket_type, adult_base_price)
            if price is None:
                print("Unknown ticket type. Choose adult, child, or senior.")
            else:
                print(f"{ticket_type} ticket: ${price:.2f}")
        elif choice == "4":
            simulate_queue()
        elif choice == "5":
            if get_yes_no("Exit ParkPulse? [Y/N]: "):
                print("Goodbye!")
                break


def simulate_queue():
    waiting = get_numeric_input("Guests in line: ")
    if waiting is None:
        return
    if waiting == 0:
        print("No one is waiting.")
        return

    cycles = 0
    while waiting > 0:
        if waiting >= max_capacity:
            boarding = max_capacity
        else:
            boarding = waiting
        waiting = waiting - boarding
        cycles = cycles + 1

        status = check_capacity(boarding, max_capacity)
        print(
            f"Cycle {cycles}: {boarding} board ({status}), "
            f"{waiting} still waiting"
        )

    minutes = cycles * minutes_per_cycle
    print(
        f"Line cleared. Ride cycles: {cycles}. "
        f"Total time: {minutes} minutes."
    )


def display_attraction_summary():
    if is_open:
        open_text = "yes"
    else:
        open_text = "no"

    utilization = calculate_utilization(current_riders, max_capacity)
    status = check_capacity(current_riders, max_capacity)
    adult = calculate_ticket_price("adult", adult_base_price)
    child = calculate_ticket_price("child", adult_base_price)
    senior = calculate_ticket_price("senior", adult_base_price)

    print(f"{ride_name} summary")
    print(f"  Open: {open_text}")
    print(f"  Riders: {current_riders} of {max_capacity}")
    print(f"  Utilization: {utilization:.2%}")
    print(f"  Capacity: {status}")
    print(
        f"  Tickets: adult ${adult:.2f}, child ${child:.2f}, "
        f"senior ${senior:.2f}"
    )


ATTRACTIONS = []


def list_attractions(attractions):
    for number, (name, capacity, riders, open_now) in enumerate(attractions, start=1):
        if not open_now:
            print(f"{number}. {name}: closed")
        else:
            status = check_capacity(riders, capacity)
            print(f"{number}. {name}: {riders}/{capacity} riders ({status})")


def find_attraction(attractions, name):
    target = name.strip().lower()
    for attraction in attractions:
        if attraction[0].lower() == target:
            return attraction
    return None


def open_attraction_names(attractions):
    names = []
    for name, capacity, riders, open_now in attractions:
        if open_now is True:
            names.append(name)
    return names


def join_queue(queue, guest):
    new_queue = queue.copy()
    new_queue.append(guest)
    return new_queue


def board_riders(queue, seats):
    boarding = queue[:seats]
    still_waiting = queue[seats:]
    return (boarding, still_waiting)

if __name__ == "__main__":
    run_menu()