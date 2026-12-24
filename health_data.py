import csv, random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
regions = ["Lagos", "Abuja", "Port Harcourt", "Kano", "Enugu"]
facilities = ["General Hospital", "Health Centre", "Clinic"]
illnesses = ["Malaria", "Respiratory Infection", "Hypertension",
             "Diabetes", "Typhoid", "Diarrheal Disease", "Other"]

folder = Path.home() / "health_project"
folder.mkdir(exist_ok=True)

with open(folder / "visits.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["visit_id", "visit_date", "region", "facility",
                "diagnosis", "age", "sex", "wait_minutes"])

    for i in range(1, 6001):
        day = date(2025, 1, 1) + timedelta(days=random.randrange(730))

        weights = [20, 12, 12, 8, 10, 10, 15]
        if day.month in [6, 7, 8, 9]:      # rainy season
            weights[0] = 40                # more malaria
        if day.month in [12, 1, 2]:        # Harmattan
            weights[1] = 30                # more respiratory infection

        diagnosis = random.choices(illnesses, weights=weights)[0]
        age = random.randint(1, 85)
        wait_minutes = random.randint(5, 120)   

        w.writerow([i, day, random.choice(regions), random.choice(facilities),
                    diagnosis, age, random.choice(["Female", "Male"]),
                    wait_minutes])

print("Saved to", folder / "visits.csv")