
import csv
from datetime import datetime

# Seuils
TEMP_MIN = 18
TEMP_MAX = 30

HUM_MIN = 30
HUM_MAX = 70

# Stockage des mesures
temperatures = []
humidites = []

# Nombre de mesures
n = int(input("Combien de mesures voulez-vous saisir ? "))

# Ouverture du fichier CSV
with open("mesures.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)
    writer.writerow(["Date et heure", "Temperature", "Humidite", "Alerte"])

    for i in range(n):

        print("\n--- Mesure", i + 1, "---")

        # Saisie manuelle
        temperature = float(input("Entrer la temperature (°C) : "))
        humidite = float(input("Entrer l'humidite (%) : "))

        temperatures.append(temperature)
        humidites.append(humidite)

        # Vérification des seuils
        alertes = []

        if temperature < TEMP_MIN or temperature > TEMP_MAX:
            alertes.append("ALERTE TEMPERATURE")

        if humidite < HUM_MIN or humidite > HUM_MAX:
            alertes.append("ALERTE HUMIDITE")

        if not alertes:
            alerte = "Normal"
        else:
            alerte = " + ".join(alertes)

        # Date et heure
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Enregistrement CSV
        writer.writerow([date, temperature, humidite, alerte])

        # Affichage
        print("Temperature :", temperature, "°C")
        print("Humidite :", humidite, "%")
        print("Etat :", alerte)

# Calcul des statistiques
print("\n===== RESULTATS FINAUX =====")

print("Temperature minimale :", min(temperatures), "°C")
print("Temperature maximale :", max(temperatures), "°C")
print("Temperature moyenne :", round(sum(temperatures)/n, 2), "°C")

print("Humidite minimale :", min(humidites), "%")
print("Humidite maximale :", max(humidites), "%")
print("Humidite moyenne :", round(sum(humidites)/n, 2), "%")

print("\nMesures enregistrees dans mesures.csv")

