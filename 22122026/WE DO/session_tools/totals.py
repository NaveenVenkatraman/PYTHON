def total_registered(rows):
    return sum(int(row["registered"]) for row in rows)
