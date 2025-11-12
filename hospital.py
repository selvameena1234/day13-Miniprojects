

class Doctor:
    def __init__(self, name, specialization, timing):
        self.name = name
        self.specialization = specialization
        self.timing = timing


class Patient:
    def __init__(self, name, age, disease):
        self.name = name
        self.age = age
        self.disease = disease


class Hospital:
    def __init__(self):
        self.doctors = []
        self.patients = []
        self.appointments = []

    def add_doctor(self):
        name = input("Enter doctor's name: ")
        specialization = input("Enter specialization: ")
        timing = input("Enter available timings: ")
        doctor = Doctor(name, specialization, timing)
        self.doctors.append(doctor)
        print("✅ Doctor added successfully!")

    def add_patient(self):
        name = input("Enter patient name: ")
        age = input("Enter age: ")
        disease = input("Enter disease: ")
        patient = Patient(name, age, disease)
        self.patients.append(patient)
        print("✅ Patient registered successfully!")

    def book_appointment(self):
        patient_name = input("Enter patient name: ")
        doctor_name = input("Enter doctor name: ")

        patient = next((p for p in self.patients if p.name == patient_name), None)
        doctor = next((d for d in self.doctors if d.name == doctor_name), None)

        if patient and doctor:
            self.appointments.append((patient, doctor))
            print("✅ Appointment booked successfully!")
        else:
            print("⚠️ Doctor or patient not found!")

    def show_doctors(self):
        print("\n📋 List of Doctors:")
        if not self.doctors:
            print("No doctors available.")
        for d in self.doctors:
            print(f"Name: {d.name}, Specialization: {d.specialization}, Timings: {d.timing}")

    def show_appointments(self):
        print("\n📅 List of Appointments:")
        if not self.appointments:
            print("No appointments found.")
        for patient, doctor in self.appointments:
            print(f"Patient: {patient.name} → Doctor: {doctor.name}")



hospital = Hospital()

while True:
    print("\n=== Hospital Management System ===")
    print("1. Add Doctor")
    print("2. Register Patient")
    print("3. Book Appointment")
    print("4. Show All Doctors")
    print("5. Show All Appointments")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        hospital.add_doctor()
    elif choice == '2':
        hospital.add_patient()
    elif choice == '3':
        hospital.book_appointment()
    elif choice == '4':
        hospital.show_doctors()
    elif choice == '5':
        hospital.show_appointments()
    elif choice == '6':
        print("👋 Exiting... Goodbye!")
        break
    else:
        print("❌ Invalid choice! Try again.")
