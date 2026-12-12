# main.py
from billing import Student, HostelBill


def read_number(prompt, cast=float, minimum=0):
    while True:
        try:
            value = cast(input(prompt))
            if value < minimum:
                print(f"Value must be at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input, try again.")


def main():
    print("--- Hostel Bill Generator ---")
    name = input("Student name: ").strip()
    roll = input("Roll number: ").strip()
    room = input("Room number: ").strip()
    month = input("Billing month (e.g. Dec-2026): ").strip()

    mess_days = read_number("Mess days attended (0-31): ", int)
    units = read_number("Electricity units used: ", float)
    laundry = read_number("Laundry (kg): ", float)
    late = read_number("Days late in payment: ", int)

    student = Student(name, roll, room)
    bill = HostelBill(student, month, mess_days, units, laundry, late)

    print()
    print(bill.format_bill())

    if input("\nSave bill to file? (y/n): ").lower() == "y":
        print("Saved as", bill.save())


if __name__ == "__main__":
    main()