#How to work with CSV and JSON files in Python

#-- CSV Files
import csv
# Read CSV file
with open("Data/bookings.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(len(row))
        print(row)

# Write CSV file
with open("Data/bookings_output.csv", "w", newline="") as file:
    fieldnames = ["pnr", "name", "row", "col"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"pnr": "21349", "name": "Alice Johnson", "row": 2, "col": 3})
    writer.writerow({"pnr": "21350", "name": "Bob Brown", "row": 1, "col": 0})

# Write CSV file with list of dictionaries
bookings = [
    {"pnr": "21351", "name": "Charlie Davis", "row": 0, "col": 1},
    {"pnr": "21352", "name": "Diana Evans", "row": 1, "col": 2},
] #list of dictionaries


with open("Data/bookings_output_list.csv", "w", newline="") as file:
    fieldnames = ["pnr", "name", "row", "col"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(bookings)


bookings_2 = {
    "BK21": {"pnr": "21345", "name": "John Doe", "row": 1, "col": 2},
    "BK34": {"pnr": "21346", "name": "Jane Smith", "row": 0, "col": 1},
    "BK08": {"pnr": "21347", "name": "Alice Johnson", "row": 2, "col": 3},
} # dictionary of dictionaries

with open("Data/bookings_output_dict.csv", "w", newline="") as file:
    fieldnames = ["booking_code", "pnr", "name", "row", "col"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    for booking_code, booking_info in bookings_2.items():
        row = {"booking_code": booking_code}
        row.update(booking_info)
        writer.writerow(row)

# Write CSV file from other CSV file
# Other CSV file is read and written to a new CSV file with the same content
with open("Data/bookings.csv", "r") as infile, open("Data/bookings_output_from_input.csv", "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in reader:
        writer.writerow(row)
# Other CSV file is read and written to a new CSV file with the selected columns only
with open("Data/bookings.csv", "r") as infile, open("Data/bookings_output_selected_columns.csv", "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    fieldnames = ["pnr", "name"]
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    for row in reader:
        writer.writerow({field: row[field] for field in fieldnames})