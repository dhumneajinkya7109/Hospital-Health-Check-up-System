"""
Hospital Check-Up Mini Project - Single File for VS Code

This beginner-friendly Python project demonstrates:
variables, operators, data types, type casting, strings, list, tuple, set,
dictionary, if/elif/else, nested if, while loop, for loop, nested loop,
functions, lambda, classes/objects, inheritance, polymorphism, module concept, built-in datetime module,
dates, pip, try/except, string formatting, file handling, and scope.
"""

from datetime import datetime, date

# Module concept:
# This single-file project imports Python's built-in datetime module above.
# In bigger projects, helper functions are often stored in separate modules.
HOSPITAL_NAME = "CarePlus Hospital"
NORMAL_TEMPERATURE = 98.6


def calculate_age(birth_year):
    """Return age using today's year."""
    current_year = date.today().year
    return current_year - birth_year


def bmi_category(bmi):
    """Return BMI category using conditional statements."""
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Normal"
    if bmi < 30:
        return "Overweight"
    return "Obese"


def emergency_level(temperature, pulse):
    """Return emergency level using nested if..else."""
    if temperature >= 103:
        if pulse > 120:
            return "High Emergency"
        return "Medium Emergency"
    if pulse > 120:
        return "Medium Emergency"
    return "Normal"


def format_money(amount):
    """Return amount using string formatting."""
    return f"Rs. {amount:.2f}"
# Python PIP concept:
# This project can run without external packages.
# To learn PIP, install colorama using:
# pip install -r requirements.txt
try:
    from colorama import Fore, Style
except ImportError:
    class Fore:
        GREEN = ""
        RED = ""
        YELLOW = ""
        CYAN = ""

    class Style:
        RESET_ALL = ""


# Basic variable declaration and data types
hospital_open = True              # bool
checkup_fee = 500.0               # float
total_patients_checked = 0        # int, global scope
welcome_message = "Welcome to "   # string

# List
patients = []

# Tuple
departments = ("General", "Cardiology", "Orthopedic", "Dermatology")

# Set
available_doctors = {"Dr. Mehta", "Dr. Sharma", "Dr. Khan"}

# Dictionary
doctor_specialization = {
    "Dr. Mehta": "General",
    "Dr. Sharma": "Cardiology",
    "Dr. Khan": "Orthopedic",
}

# Lambda function
calculate_discount = lambda fee: fee * 0.10


class Person:
    """Base class."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        return f"Name: {self.name}, Age: {self.age}"


class Patient(Person):
    """Patient inherits from Person."""

    def __init__(self, name, age, gender, weight, height, temperature, pulse):
        super().__init__(name, age)
        self.gender = gender
        self.weight = weight
        self.height = height
        self.temperature = temperature
        self.pulse = pulse

    def calculate_bmi(self):
        return self.weight / (self.height ** 2)

    # Polymorphism: same method name as Person, different behavior
    def show_details(self):
        bmi = self.calculate_bmi()
        return (
            f"Patient: {self.name}, Age: {self.age}, Gender: {self.gender}, "
            f"BMI: {bmi:.2f} ({bmi_category(bmi)})"
        )


class Doctor(Person):
    """Doctor inherits from Person."""

    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    # Polymorphism
    def show_details(self):
        return f"Doctor: {self.name}, Specialization: {self.specialization}"


def print_header():
    """Function using string operation and formatting."""
    print(Fore.CYAN + "=" * 55 + Style.RESET_ALL)
    print(f"{welcome_message}{HOSPITAL_NAME}".center(55))
    print("Hospital Check-Up Management System".center(55))
    print(Fore.CYAN + "=" * 55 + Style.RESET_ALL)


def add_patient():
    """Add patient using type casting and try...except."""
    global total_patients_checked

    try:
        name = input("Enter patient name: ").strip().title()
        birth_year = int(input("Enter birth year: "))
        gender = input("Enter gender: ").strip().capitalize()

        # Type casting string input to float/int
        weight = float(input("Enter weight in kg: "))
        height = float(input("Enter height in meter, example 1.70: "))
        temperature = float(input("Enter body temperature in Fahrenheit: "))
        pulse = int(input("Enter pulse rate: "))

        age = calculate_age(birth_year)
        patient = Patient(name, age, gender, weight, height, temperature, pulse)
        patients.append(patient)
        total_patients_checked += 1

        print(Fore.GREEN + "Patient added successfully!" + Style.RESET_ALL)
    except ValueError:
        print(Fore.RED + "Invalid input. Please enter numbers where required." + Style.RESET_ALL)


def show_patients():
    """Display patients using for loop."""
    if not patients:
        print(Fore.YELLOW + "No patients found." + Style.RESET_ALL)
        return

    print("\nPatient List:")
    for index, patient in enumerate(patients, start=1):
        print(f"{index}. {patient.show_details()}")


def assign_doctor():
    """Assign doctor using dictionary, set, tuple, and conditional statements."""
    if not patients:
        print(Fore.YELLOW + "Please add a patient first." + Style.RESET_ALL)
        return

    show_patients()
    try:
        patient_number = int(input("Choose patient number: "))
        patient = patients[patient_number - 1]
    except (ValueError, IndexError):
        print(Fore.RED + "Invalid patient number." + Style.RESET_ALL)
        return

    print("\nDepartments:")
    for department in departments:
        print(f"- {department}")

    selected_department = input("Enter department: ").strip().title()

    if selected_department in departments:
        matched_doctors = []
        for doctor, specialization in doctor_specialization.items():
            if specialization == selected_department and doctor in available_doctors:
                matched_doctors.append(doctor)

        if matched_doctors:
            print(f"{patient.name} is assigned to {matched_doctors[0]}.")
        else:
            print("No doctor available for this department.")
    else:
        print("Department not found.")


def generate_report():
    """Generate report using operators, nested if, lambda, and file handling."""
    if not patients:
        print(Fore.YELLOW + "No patients available for report." + Style.RESET_ALL)
        return

    filename = "patient_reports.txt"

    with open(filename, "a", encoding="utf-8") as file:
        file.write("\n--- Hospital Check-Up Report ---\n")
        file.write(f"Date: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}\n")

        for patient in patients:
            bmi = patient.calculate_bmi()
            level = emergency_level(patient.temperature, patient.pulse)

            # Types of operators
            final_fee = checkup_fee - calculate_discount(checkup_fee)  # arithmetic
            is_adult = patient.age >= 18                               # comparison
            needs_attention = level != "Normal"                        # comparison
            eligible_discount = is_adult and hospital_open              # logical

            # if..elif..else
            if patient.temperature > 100:
                fever_status = "Fever"
            elif patient.temperature < 95:
                fever_status = "Low Temperature"
            else:
                fever_status = "Normal Temperature"

            report = (
                f"\nName: {patient.name}\n"
                f"Age: {patient.age}\n"
                f"Adult: {is_adult}\n"
                f"BMI: {bmi:.2f} - {bmi_category(bmi)}\n"
                f"Temperature Status: {fever_status}\n"
                f"Emergency Level: {level}\n"
                f"Needs Attention: {needs_attention}\n"
                f"Discount Applied: {eligible_discount}\n"
                f"Final Fee: {format_money(final_fee)}\n"
            )

            print(report)
            file.write(report)

    print(Fore.GREEN + f"Report saved in {filename}" + Style.RESET_ALL)


def nested_loop_demo():
    """Nested loop example: print weekly room check schedule."""
    rooms = ["Room 101", "Room 102", "Room 103"]
    days = ["Monday", "Tuesday", "Wednesday"]

    print("\nRoom Check Schedule:")
    for day in days:
        print(day)
        for room in rooms:
            print(f"  - Clean and inspect {room}")


def medicine_reminder():
    """Create a simple medicine reminder using list and dictionary."""
    reminders = []

    print("\nMedicine Reminder Entry")
    try:
        total = int(input("How many medicines do you want to add? "))
    except ValueError:
        print(Fore.RED + "Please enter a valid number." + Style.RESET_ALL)
        return

    for number in range(1, total + 1):
        medicine_name = input(f"Enter medicine {number} name: ").strip().title()
        dose = input("Enter dose, example 1 tablet: ").strip()
        time = input("Enter time, example 9:00 AM: ").strip()

        reminder = {
            "medicine": medicine_name,
            "dose": dose,
            "time": time,
        }
        reminders.append(reminder)

    if reminders:
        print("\nMedicine Reminder List:")
        for reminder in reminders:
            print(
                f"Take {reminder['dose']} of {reminder['medicine']} "
                f"at {reminder['time']}."
            )


def show_scope_demo():
    """Show local and global scope."""
    local_message = "This message is inside a function, so it has local scope."
    print(local_message)
    print(f"Total patients checked, from global scope: {total_patients_checked}")


def main_menu():
    """Main menu using while loop."""
    while hospital_open:
        print_header()
        print("1. Add Patient")
        print("2. Show Patients")
        print("3. Assign Doctor")
        print("4. Generate Report")
        print("5. Show Nested Loop Schedule")
        print("6. Show Scope Demo")
        print("7. Medicine Reminder")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            show_patients()
        elif choice == "3":
            assign_doctor()
        elif choice == "4":
            generate_report()
        elif choice == "5":
            nested_loop_demo()
        elif choice == "6":
            show_scope_demo()
        elif choice == "7":
            medicine_reminder()
        elif choice == "8":
            print("Thank you for using the Hospital Check-Up System.")
            break
        else:
            print(Fore.RED + "Invalid choice. Try again." + Style.RESET_ALL)

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main_menu()