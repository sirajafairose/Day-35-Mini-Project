#Hospital Management System

from abc import ABC, abstractmethod
from datetime import datetime



class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @abstractmethod
    def get_role(self):
        pass


class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization
        self.patients = []   

    def assign_patient(self, patient):
        self.patients.append(patient)

    def get_role(self):
        return f"Doctor {self.name}, {self.specialization}"



class Patient(Person):
    def __init__(self, name, age, patient_id):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.appointments = []

    def add_appointment(self, appointment):
        self.appointments.append(appointment)

    def get_role(self):
        return f"Patient {self.name}, ID: {self.patient_id}"



class Appointment:
    def __init__(self, patient, doctor, date_time):
        self.patient = patient     
        self.doctor = doctor        
        self.date_time = date_time
        self.prescription = None

    def assign_prescription(self, prescription):
        self.prescription = prescription

    def __str__(self):
        return f"Appointment: {self.patient.name} with Dr. {self.doctor.name} at {self.date_time}"



class Prescription:
    def __init__(self, medicines, advice):
        self.medicines = medicines
        self.advice = advice

    def __str__(self):
        meds = ", ".join(self.medicines)
        return f"Prescription:\n Medicines: {meds}\n Advice: {self.advice}"



if __name__ == "__main__":

    doc = Doctor("Smith", 45, "Cardiologist")
    pat = Patient("Alice", 30, "P1001")

 
    appt = Appointment(pat, doc, datetime(2025, 8, 21, 14, 30))
    pat.add_appointment(appt)
    doc.assign_patient(pat)

 
    pres = Prescription(["Aspirin", "Beta Blocker"], "Take medicines after meals, rest well")
    appt.assign_prescription(pres)

   
    print(doc.get_role())
    print(pat.get_role())
    print(appt)
    print(appt.prescription)
