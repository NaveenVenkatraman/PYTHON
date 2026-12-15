access_code = input("Enter the access code : ").strip().upper()
if("LAB" in access_code and "-" not in access_code):
    print("Cleaned Code : ",access_code)
    print("Accepted")
else:
    print("Cleaned Code : ",access_code)
    print("Rejected")
