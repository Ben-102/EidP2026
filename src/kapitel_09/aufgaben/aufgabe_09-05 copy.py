import pickle


class Spieler:
    def __init__(self, name, score):
        self.name = name
        self.score = score


# Highscore-Liste laden
try:
    with open("highscore.pkl", "rb") as datei:
        highscores = pickle.load(datei)
except FileNotFoundError:
    highscores = []


# Neue Spielerdaten abfragen
name = input("Gib deinen Namen ein: ")
score = int(input("Gib deinen Score ein: "))

# Spieler erstellen und hinzufügen
spieler = Spieler(name, score)
highscores.append(spieler)

# Nach Score absteigend sortieren
highscores.sort(key=lambda s: s.score, reverse=True)

# Highscore-Liste speichern
with open("highscore.pkl", "wb") as datei:
    pickle.dump(highscores, datei)

print("Highscore gespeichert!")

# Top 5 ausgeben
print("\n--- HIGHSCORE ---")

for spieler in highscores[:5]:
    print(f"{spieler.name}: {spieler.score}")
