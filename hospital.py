from models import Patient, Doctor, Appointment
from storage import load_data, save_data
from validators import (
    input_text, input_int, input_choice,
    input_phone, input_date, input_time
)


class Hospital:
    def __init__(self):
        data = load_data()
        self.patients = {
            key: Patient(**value)
            for key, value in data.get("patients", {}).items()
        }
        self.doctors = {
            key: Doctor(**value)
            for key, value in data.get("doctors", {}).items()
        }
        self.appointments = {
            key: Appointment(**value)
            for key, value in data.get("appointments", {}).items()
        }

    def save(self):
        data = {
            "patients": {key: value.to_dict() for key, value in self.patients.items()},
            "doctors": {key: value.to_dict() for key, value in self.doctors.items()},
            "appointments": {
                key: value.to_dict() for key, value in self.appointments.items()
            },
        }
        save_data(data)

    @staticmethod
    def _next_id(prefix, store):
        numbers = [int(key[len(prefix):]) for key in store]
        next_number = max(numbers) + 1 if numbers else 1
        return f"{prefix}{next_number:03d}"

    # Patient management
    def add_patient(self):
        print("\\n--- Add Patient ---")
        name = input_text("Name: ")
        age = input_int("Age: ", 0, 120)
        gender = input_choice("Gender (M/F/O): ", ["M", "F", "O"])
        phone = input_phone("Phone (10 digits): ")
        address = input_text("Address: ")
        disease = input_text("Disease / Problem: ")
        pid = self._next_id("P", self.patients)
        self.patients[pid] = Patient(pid, name, age, gender, phone, address, disease)
        self.save()
        print(f"Patient added successfully. Patient ID = {pid}")

    def view_patients(self):
        print("\\n--- All Patients ---")
        if not self.patients:
            print("No patients found.")
        for patient in self.patients.values():
            print(patient)

    def search_patient(self):
        key = input_text("Enter patient ID or name: ").lower()
        found = [
            patient for patient in self.patients.values()
            if key == patient.pid.lower() or key in patient.name.lower()
        ]
        if not found:
            print("No matching patient.")
        for patient in found:
            print(patient)

    def update_patient(self):
        pid = input_text("Enter Patient ID to update: ").upper()
        patient = self.patients.get(pid)
        if not patient:
            print("Patient not found.")
            return

        print("Leave blank to keep the current value.")
        name = input(f"Name [{patient.name}]: ").strip()
        phone = input(f"Phone [{patient.phone}]: ").strip()
        address = input(f"Address [{patient.address}]: ").strip()
        disease = input(f"Problem [{patient.disease}]: ").strip()

        if name:
            patient.name = name
        if phone:
            if phone.isdigit() and len(phone) == 10:
                patient.phone = phone
            else:
                print("Invalid phone, keeping old one.")
        if address:
            patient.address = address
        if disease:
            patient.disease = disease

        self.save()
        print("Patient updated.")

    def delete_patient(self):
        pid = input_text("Enter Patient ID to delete: ").upper()
        if pid not in self.patients:
            print("Patient not found.")
            return

        active = [
            appointment for appointment in self.appointments.values()
            if appointment.pid == pid and appointment.status == "Scheduled"
        ]
        if active:
            print("Cannot delete: patient has scheduled appointments. Cancel them first.")
            return

        del self.patients[pid]
        self.save()
        print("Patient deleted.")

    # Doctor management
    def add_doctor(self):
        print("\\n--- Add Doctor ---")
        name = input_text("Doctor name: ")
        specialization = input_text("Specialization: ")
        phone = input_phone("Phone (10 digits): ")
        fee = input_int("Consultation fee (Rs): ", 0, 100000)
        did = self._next_id("D", self.doctors)
        self.doctors[did] = Doctor(did, name, specialization, phone, fee)
        self.save()
        print(f"Doctor added successfully. Doctor ID = {did}")

    def view_doctors(self):
        print("\\n--- All Doctors ---")
        if not self.doctors:
            print("No doctors found.")
        for doctor in self.doctors.values():
            print(doctor)

    def search_doctor(self):
        key = input_text("Enter doctor name or specialization: ").lower()
        found = [
            doctor for doctor in self.doctors.values()
            if key in doctor.name.lower()
            or key in doctor.specialization.lower()
            or key == doctor.did.lower()
        ]
        if not found:
            print("No matching doctor.")
        for doctor in found:
            print(doctor)

    # Appointment management
    def book_appointment(self):
        print("\\n--- Book Appointment ---")
        if not self.patients or not self.doctors:
            print("Add at least one patient and one doctor first.")
            return

        pid = input_text("Patient ID: ").upper()
        if pid not in self.patients:
            print("Patient not found.")
            return

        self.view_doctors()
        did = input_text("Doctor ID: ").upper()
        if did not in self.doctors:
            print("Doctor not found.")
            return

        date = input_date("Date (DD-MM-YYYY): ")
        time = input_time("Time (HH:MM, 24-hour): ")

        for appointment in self.appointments.values():
            if (appointment.did == did and appointment.date == date
                    and appointment.time == time
                    and appointment.status == "Scheduled"):
                print("Doctor already has an appointment at that date and time. Choose another slot.")
                return

        aid = self._next_id("A", self.appointments)
        self.appointments[aid] = Appointment(aid, pid, did, date, time)
        self.save()
        doctor = self.doctors[did]
        print(f"Appointment booked. ID = {aid} | Dr. {doctor.name} | "
              f"{date} {time} | Fee: Rs.{doctor.fee}")

    def _print_appointment(self, appointment):
        patient = self.patients.get(appointment.pid)
        doctor = self.doctors.get(appointment.did)
        patient_name = patient.name if patient else "Unknown"
        doctor_name = doctor.name if doctor else "Unknown"
        print(
            f"ID: {appointment.aid} | Patient: {patient_name} ({appointment.pid}) | "
            f"Dr. {doctor_name} ({appointment.did}) | "
            f"{appointment.date} {appointment.time} | Status: {appointment.status}"
        )

    def view_appointments(self, status=None):
        print("\\n--- Appointments ---")
        items = [
            appointment for appointment in self.appointments.values()
            if status is None or appointment.status == status
        ]
        if not items:
            print("No appointments found.")
        for appointment in items:
            self._print_appointment(appointment)

    def search_appointments(self):
        print("1. By Patient ID\\n2. By Doctor ID\\n3. By Date")
        choice = input_choice("Choose: ", ["1", "2", "3"])

        if choice == "1":
            key = input_text("Patient ID: ").upper()
            results = [a for a in self.appointments.values() if a.pid == key]
        elif choice == "2":
            key = input_text("Doctor ID: ").upper()
            results = [a for a in self.appointments.values() if a.did == key]
        else:
            key = input_date("Date (DD-MM-YYYY): ")
            results = [a for a in self.appointments.values() if a.date == key]

        if not results:
            print("No appointments found.")
        for appointment in results:
            self._print_appointment(appointment)

    def change_status(self, new_status):
        aid = input_text("Enter Appointment ID: ").upper()
        appointment = self.appointments.get(aid)
        if not appointment:
            print("Appointment not found.")
            return
        if appointment.status != "Scheduled":
            print(f"Appointment is already {appointment.status}.")
            return

        appointment.status = new_status
        self.save()
        print(f"Appointment {new_status.lower()}.")

    def bill(self):
        aid = input_text("Enter Appointment ID for bill: ").upper()
        appointment = self.appointments.get(aid)
        if not appointment:
            print("Appointment not found.")
            return

        patient = self.patients.get(appointment.pid)
        doctor = self.doctors.get(appointment.did)
        print("\\n========== HOSPITAL BILL ==========")
        print(f"Appointment : {appointment.aid}   Date: {appointment.date} {appointment.time}")
        print(f"Patient     : {patient.name if patient else 'Unknown'}")
        print(f"Doctor      : Dr. {doctor.name if doctor else 'Unknown'} "
              f"({doctor.specialization if doctor else '-'})")
        print(f"Status      : {appointment.status}")
        print(f"Fee         : Rs.{doctor.fee if doctor else 0}")
        print("===================================")
