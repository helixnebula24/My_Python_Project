# Dictionaries
booking = {"pnr": "21345", "name": "John Doe", "row": 1, "col": 2}
print(booking["pnr"]) # direct access
print(booking.get("name")) # using get method
# Add a new key-value pair
booking["status"] = "confirmed"
print(booking.keys()) # print all keys
print(booking.values()) # print all values

# providing a list of keys to get values
print(list(booking.keys())) # print(list(booking.values())) # convert values to list

# Dictionary of dictionaries
bookings = {
    "BK21": {"pnr": "21345", "name": "John Doe", "row": 1, "col": 2},
    "BK34": {"pnr": "21346", "name": "Jane Smith", "row": 0, "col": 1},
    "BK08": {"pnr": "21347", "name": "Alice Johnson", "row": 2, "col": 3},
}
print(bookings["BK34"]["name"]) # access nested dictionary value

# append a new booking to the dictionary of dictionaries
bookings["BK45"] = {"pnr": "21348", "name": "Bob Brown", "row": 1, "col": 0}
print(bookings)

#iterate through dictionary of dictionaries
for booking_code in bookings:
    print(booking_code, bookings[booking_code]["name"], bookings[booking_code]["row"], bookings[booking_code]["col"])   
    if bookings[booking_code]["pnr"]== "21345":
        print("Booking found:", booking_code, bookings[booking_code]["name"])

for booking_code, booking_info in bookings.items(): #using items() method to get both key and value
    print(booking_code, booking_info["name"], booking_info["row"], booking_info["col"])
    if booking_info["pnr"]== "21345":
        print("Booking found:", booking_code, booking_info["name"])


# tuples
booking_tuple = ("21345", "MAS", "NDLS", 24)
print(booking_tuple[0]) # access tuple element  



# SETS
booking_set = {"21345", "21346", "21347"}
print(booking_set)

#find the intersection of two sets
booking_set_2 = {"21346", "21348", "21349"}
print(booking_set.intersection(booking_set_2)) # find common elements in both sets
#present in booking_set but not in booking_set_2
print(booking_set.difference(booking_set_2)) # find elements present in booking_set but not in booking_set_2

booking_set.add("21348") # add a new element to the set
print(booking_set)