import json

patients_database = []

def register_patient(full_name, age, phone, insurance_active):
    status = "Active" if insurance_active else "Inactive (Self-Pay)"
    patient_record = {
        "patient_id": len(patients_database) + 1,
        "full_name": full_name,
        "age": age,
        "phone": phone,
        "insurance_status": status
    }
    patients_database.append(patient_record)
    print(f"Registered patient: {full_name} | Status: {status}")

def save_database(filename="patients.json"):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(patients_database, file, ensure_ascii=False, indent=4)
    print(f"Database successfully exported to {filename}.")

if __name__ == "__main__":
    register_patient("Al Bundy", 45, "+359888123456", True)
    register_patient("Peggy Bundy", 43, "+359888654321", False)
    save_database()
