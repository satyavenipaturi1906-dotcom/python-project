from validators import input_choice


def patient_menu(hospital):
    actions = {
        "1": hospital.add_patient,
        "2": hospital.view_patients,
        "3": hospital.search_patient,
        "4": hospital.update_patient,
        "5": hospital.delete_patient,
    }

    while True:
        print("\\n--- PATIENT MENU ---")
        print("1. Add Patient\\n2. View All Patients\\n3. Search Patient\\n"
              "4. Update Patient\\n5. Delete Patient\\n0. Back")
        choice = input("Choice: ").strip()
        if choice == "0":
            return
        actions.get(choice, lambda: print("Invalid choice."))()


def doctor_menu(hospital):
    actions = {
        "1": hospital.add_doctor,
        "2": hospital.view_doctors,
        "3": hospital.search_doctor,
    }

    while True:
        print("\\n--- DOCTOR MENU ---")
        print("1. Add Doctor\\n2. View All Doctors\\n3. Search Doctor\\n0. Back")
        choice = input("Choice: ").strip()
        if choice == "0":
            return
        actions.get(choice, lambda: print("Invalid choice."))()


def appointment_menu(hospital):
    while True:
        print("\\n--- APPOINTMENT MENU ---")
        print("1. Book Appointment\\n2. View All Appointments\\n"
              "3. View Scheduled Only\\n4. Search Appointments\\n"
              "5. Cancel Appointment\\n6. Mark as Completed\\n"
              "7. Print Bill\\n0. Back")
        choice = input("Choice: ").strip()

        if choice == "0":
            return
        elif choice == "1":
            hospital.book_appointment()
        elif choice == "2":
            hospital.view_appointments()
        elif choice == "3":
            hospital.view_appointments("Scheduled")
        elif choice == "4":
            hospital.search_appointments()
        elif choice == "5":
            hospital.change_status("Cancelled")
        elif choice == "6":
            hospital.change_status("Completed")
        elif choice == "7":
            hospital.bill()
        else:
            print("Invalid choice.")
