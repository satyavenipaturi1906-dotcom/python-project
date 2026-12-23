from hospital import Hospital
from menus import patient_menu, doctor_menu, appointment_menu


def main():
    hospital = Hospital()

    while True:
        print("\\n" + "=" * 45)
        print("  HOSPITAL PATIENT & APPOINTMENT MANAGEMENT")
        print("=" * 45)
        print("1. Patient Management\\n2. Doctor Management\\n"
              "3. Appointment Management\\n0. Exit")

        choice = input("Choice: ").strip()

        if choice == "1":
            patient_menu(hospital)
        elif choice == "2":
            doctor_menu(hospital)
        elif choice == "3":
            appointment_menu(hospital)
        elif choice == "0":
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
