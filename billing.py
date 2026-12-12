"""billing.py - data loading and bill calculation for the Hostel Bill Generator."""

DATA_FILE = "hostel.txt"
TAX_RATE = 0.05       # 5% tax on mess and extra charges (room rent is not taxed)
SERVICE_CHARGE = 50.00  # fixed monthly service charge

# Extra items a student can be billed for: code -> (description, rate)
EXTRAS = {
    "1": ("Laundry (per kg)", 25.00),
    "2": ("Electricity (per unit)", 8.00),
    "3": ("Guest meal (per meal)", 60.00),
    "4": ("Late fee (per day)", 20.00),
}


def load_students(filename=DATA_FILE):
    """Read hostel.txt and return {roll_no: dict}. Bad lines are skipped with a warning."""
    students = {}
    try:
        with open(filename, "r") as f:
            for n, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    roll, name, room, rent, mess = [p.strip() for p in line.split(",")]
                    students[roll.upper()] = {
                        "roll": roll.upper(), "name": name, "room": room,
                        "rent": float(rent), "mess": float(mess),
                    }
                except ValueError:
                    print(f"Warning: line {n} in {filename} is invalid and was skipped.")
    except FileNotFoundError:
        print(f"Error: data file '{filename}' not found.")
    return students


def parse_quantity(text):
    """Quantity must be a positive whole number. Raises ValueError with a clear message."""
    text = text.strip()
    if not text.isdigit() or int(text) <= 0:
        raise ValueError("Quantity must be a positive whole number (1, 2, 3 ...).")
    return int(text)


def make_line(description, rate, qty):
    """One bill line: (description, rate, qty, amount) with amount rounded to 2 decimals."""
    return (description, round(rate, 2), qty, round(rate * qty, 2))


def start_bill(student, months, mess_days):
    """Create a bill with the two standard lines: room rent and mess charges."""
    return [
        make_line("Room rent (per month)", student["rent"], months),
        make_line("Mess charges (per day)", student["mess"], mess_days),
    ]


def subtotal(lines):
    return round(sum(l[3] for l in lines), 2)


def calculate_totals(lines):
    """Return dict with subtotal, tax, service charge and grand total.
    Tax = TAX_RATE x (subtotal - room rent). Grand total = subtotal + tax + service."""
    sub = subtotal(lines)
    rent = lines[0][3]  # first line is always room rent
    tax = round((sub - rent) * TAX_RATE, 2)
    total = round(sub + tax + SERVICE_CHARGE, 2)
    return {"subtotal": sub, "tax": tax, "service": SERVICE_CHARGE, "total": total}


def format_bill(student, lines, month_label):
    """Return the bill as a printable string."""
    t = calculate_totals(lines)
    w = 62
    out = ["=" * w, "COLLEGE HOSTEL - MONTHLY BILL".center(w), "=" * w,
           f"Student : {student['name']} ({student['roll']})",
           f"Room    : {student['room']}        Month: {month_label}",
           "-" * w, f"{'Item':<28}{'Rate':>9}{'Qty':>6}{'Amount':>12}", "-" * w]
    for d, r, q, a in lines:
        out.append(f"{d:<28}{r:>9.2f}{q:>6}{a:>12.2f}")
    out += ["-" * w,
            f"{'Subtotal':<43}{t['subtotal']:>12.2f}",
            f"{'Tax (5% on mess & extras)':<43}{t['tax']:>12.2f}",
            f"{'Service charge':<43}{t['service']:>12.2f}",
            "=" * w,
            f"{'GRAND TOTAL (Rs.)':<43}{t['total']:>12.2f}", "=" * w]
    return "\n".join(out)
