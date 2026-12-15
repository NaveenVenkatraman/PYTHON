attendee = input("Enter attendee name: ")
ticket_quantity = int(input("Enter ticket quantity: "))
price_per_ticket = float(input("Enter price per ticket: "))

total = ticket_quantity * price_per_ticket


print("\nPercent formatting:")
print("Attendee: %s | Tickets: %.2f | Total: %.2f" % (attendee, ticket_quantity, total))


print("\nstr.format():")
print("Attendee: {} | Tickets: {:.2f} | Total: {:.2f}".format(attendee, ticket_quantity, total))


print("\nf-string:")
print(f"Attendee: {attendee} | Tickets: {ticket_quantity:.2f} | Total: {total:.2f}")