# import csv
# with open("Data/morning_slots.csv", "r") as file:
#     reader = csv.DictReader(file)
#     print(reader.fieldnames)
#     x = 0
#     for row in reader:
#         if row["hub_code"] == "NORTH":
#             x += 1
#     print(x)
#     with open("Data/morning_slots.csv", "r") as file:
#         row = next(csv.DictReader(file))
#         print(row)

# import csv
# with open("Data/morning_slots.csv", "r") as file:
#     reader = csv.DictReader(file)
#     export = []
#     for i in reader:
#         if i["hub_code"] == "EAST" and i["boxes_packed"].strip():
#             export.append({
#                 "slot_id": i["slot_id"],
#                 "item_name": i["item_name"],
#                 "boxes_packed": i["boxes_packed"]
#             })
#     print(len(export), export[0]["slot_id"])

# with open("Data/export.csv", "w", newline='') as new_file:
#     writer = csv.DictWriter(new_file, fieldnames=["slot_id","item_name","boxes_packed"])
#     writer.writeheader()
#     writer.writerows(export)


# ---------------- Assigment --------------------

# import csv

# sample_lines = [
#     "slot_id,hub_code,item_name,boxes_packed",
#     "SL201,West,Rice,18",
#     "SL202,North,Oil,25",
#     "SL203,West,Sugar,  ",
#     "SL204,West,Rice,12",
#     "SL205,East,Salt,9",
#     "SL206,West,Tea,20",
#     "SL207,West,Sugar,",
#     "SL208,North,Rice,14",
# ]


# def export_hub(lines, hub):
#     export = []
#     reader = csv.DictReader(lines)
#     for row in reader:
#         boxes = row["boxes_packed"]
#         if row["hub_code"] == hub and boxes is not None and boxes.strip():
#             export.append({
#                 "slot_id": row["slot_id"],
#                 "item_name": row["item_name"],
#                 "boxes_packed": boxes
#             })
#     return export


# export = export_hub(sample_lines, "West")
# print("Exported rows:", len(export))
# print("First slot:", export[0]["slot_id"])
# items = sorted({row["item_name"] for row in export})
# print("Distinct items:", items)

