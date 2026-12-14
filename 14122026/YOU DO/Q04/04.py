
clinic = {
    "name": "Green Clinic",
    "city": "Coimbatore",
    "appointments": {
        "A101": {
            "patient": "Ravi",
            "time": "09:30",
            "status": "Confirmed"
        },
        "A102": {
            "patient": "Nila",
            "time": "10:15",
            "status": "Pending"
        }
    }
}

print("City:", clinic["city"])

print("Nila's appointment time:", clinic["appointments"]["A102"]["time"])

clinic["appointments"]["A102"]["status"] = "Confirmed"

clinic["appointments"]["A101"]["room"] = 2

for id, record in clinic["appointments"].items():
    print(id, ":", record)
