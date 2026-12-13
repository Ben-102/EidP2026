import csv

kunden = [
    {"kunden_nr": 138669, "name": "Oskar Finke", "stadt": "Rostock"},
    {"kunden_nr": 538523, "name": "Ludwig Ludwig", "stadt": "Berlin"},
]

feldnamen = ["kunden_nr", "name", "stadt"]

with open("kunden.csv", "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=feldnamen)

    writer.writeheader()
    writer.writerows(kunden)
