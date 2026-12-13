# Aufgabe 09-04
#  TODO: Ihre Lösung hier
import json

preis = 0

with open("order_B-2025-42.json", "r") as Bestellung:
    Bestellung0 = json.load(Bestellung)

for i in Bestellung0["artikel"]:
    preis += i["menge"] * i["preis_pro_stueck"]

print(f"Gesamtpreis für Bestellung B-2025-42: {preis} EUR")
