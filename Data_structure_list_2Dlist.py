# Data Structures
# List and indexing
passangers = ["Meera", "Arjun", "Priya S.", "Dev", "Riya", "Kiran M."]
users = []
berth_fees = [420, 420, 350, 350, 280, 280]


# print from list
print(passangers[0])  # Output: Meera
print(passangers[5])  # Output: Kiran M.
print(passangers[-1])  # Output: Kiran M.

# print multiple items from list
print(passangers[0:4])  # Output: ['Meera', 'Arjun', 'Priya S.', 'Dev']   # alsways start from 0 and end at +1  

#print last 3 items from list
print(passangers[-3:])  # Output: ['Dev', 'Riya', 'Kiran M.']

# print in reverse order
print (passangers[-1::-1])  # Output: ['Kiran M.', 'Riya', 'Dev', 'Priya S.', 'Arjun', 'Meera']

# print the index of an item in the list
print(passangers.index("Meera")+1)  # Output: 1

# print the length of the list
print(len(passangers))  # Output: 6
print(len(berth_fees))  # Output: 6
print(len(users))  # Output: 0

# looping through a list
for i in passangers:
    print("first "+str(passangers.index(i)+1), i)

# appending to a list
users.append("Meera") 
users.append(passangers[1])
print(users)  # Output: ['Meera', 'Arjun']
    # ------------ append using loop ------------
for i in passangers[-1::-1]:
    if i not in users:
        users.append(i)
print(users)  # Output: ['Meera', 'Arjun', 'Kiran M.', 'Riya', 'Dev', 'Priya S.']


# 2D Lists
coach = [["LB", "MB", "UB"], ["LB", "MB", "UB"], ["SL", "SU", ""]]
print (coach[0][1]) 
print (coach[2][0])
coach[1][2] = "Reserved"
print (coach[1][2])  # Output: Reserved

# print the whole of row 1
print(coach[1])  # Output: ['LB', 'MB', 'Reserved']

#  enumerate function
for index, value in enumerate(passangers):
    print("Passenger", index + 1, ":", value)

for row_index, row_value in enumerate(coach):
    for col_index, col_value in enumerate(row_value):
        if col_value == "Reserved":
            print(col_value, row_index , col_index)


units = [18, 25, 18, 9, 31]
ranked = sorted(units)
top = sorted(units, reverse=True)
print(ranked)  # Output: [9, 18, 18, 25, 31]
print(top)  # Output: [31, 25, 18, 18, 9]
print(ranked[-2:]) # Output: [25, 31]
print(ranked[::2]) # Output: [9, 18, 31]
print(top[0:2]) # Output: [31, 25]

route = ["Farm", "Mill", "Park", "Lake", "Fort", "Dock", "Yard"]
route.append("Gate")
route[-2] = "Port"
print(route) 
print(route[-1:-4:-1])  
print(route[-4:-1])  
print(route[1:6:2])

rooms = [
    ["Free", "Taken", "Free"],
    ["Taken", "Taken", "Free"],
    ["Free", "Taken", "Taken"],
]
rooms[0][2] = "Taken"
rooms.append(["Taken", "Free", "Taken"])

print(rooms)

for floor, row in enumerate(rooms):
    for room, status in enumerate(row):
        if status == "Free":
            print("Free", floor, room)
print(rooms[1][:])



seats = [
    ["Booked", "Free", "Booked", "Booked"],
    ["Booked", "Booked", "Booked", "Free"],
    ["Free", "Booked", "Booked", "Booked"],
    ["Booked", "Booked", "Free", "Booked"],
]
waiting = ["BK21", "BK34", "BK08", "BK45", "BK17", "BK52"]

free_seats = []
for row_index, row_value in enumerate(seats):
    for col_index, col_value in enumerate(row_value):
        if col_value == "Free":
            free_seats.append((row_index, col_index))

# TODO (Tasks 2 and 4): put waiting booking codes into the free seats
for row_index, row_value in enumerate(seats):
    for col_index, col_value in enumerate(row_value):
        if col_value == "Free":
           booking_code = waiting[0]
           seats[row_index][col_index] = booking_code
           waiting = waiting[1:]
        
still_waiting = []
# TODO (Task 3): store the bookings that did not get a seat

still_waiting = waiting  # store the bookings that did not get a seat

print("Free seats:", free_seats)
for row in seats:
    print(row)
print("Still waiting:", still_waiting)


