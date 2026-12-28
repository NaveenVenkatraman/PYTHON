def loan_days(category):
    days = {"student": 14, "staff": 21}
    key = category.lower()
    if key not in days:
        raise ValueError(f"Unknown category: {category}")
    return days[key]
