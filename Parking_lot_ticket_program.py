# Parking Lot Program

# Objective: Simulate a parking lot system with multiple cars,Add extra charges for cars parked more than 8 hours.

print("Welcome to the Extended Parking Lot System")
print("------------------------------------------")

# Base rate per hour
base_rate = 5

# Extra rate for hours above 8
extra_rate_per_hour = 2

while True:
    # Parking hours for the Car
    hours = int(input("Enter total parking hours for the car: "))

    # Calculate total fee
    if hours <= 8:
        total_fee = hours * base_rate
    else:
        extra_hours = hours - 8
        total_fee = (8 * base_rate) + (extra_hours *
                                       (base_rate + extra_rate_per_hour))

    # Display parking summary
    print()
    print("Parking Summary")
    print("----------------")
    print("Total Hours Parked:", hours)
    print("Base Rate Per Hour:", base_rate)
    if hours > 8:
        print("Extra Hours:", extra_hours)
        print("Extra Rate Per Hour:", base_rate + extra_rate_per_hour)
    print("Total Parking Fee:", total_fee)
    print("----------------")

    # Continue or exit
    more = input("Do you want to enter another car? (y/n): ").lower()
    if more != 'y':
        print()
        print("Thank you for using our parking lot !")
        break
