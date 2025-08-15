<<<<<<< HEAD
import os
from datetime import datetime, timedelta
import random

ROOT = "heapdump"
INSTANCES = [f"BADR{i:02}" for i in range(1, 6)]  # Instances BADR01 à BADR05
TYPES = ["heapdump", "javacore"]

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days), hours=random.randint(0, 23))

def generate_files(nb_files=50, max_file_size=500_000):
    os.makedirs(ROOT, exist_ok=True)
    start = datetime(2022, 1, 1)  # Début de la période
    end = datetime(2025, 12, 31)  # Fin de la période
    current_date = start

    # Générer un fichier pour chaque jour de la période
    while current_date <= end:
        instance = random.choice(INSTANCES)
        typ = random.choice(TYPES)
        year = current_date.strftime("%Y")
        month = current_date.strftime("%m")
        day = current_date.strftime("%Y%m%d")
        hour = f"{random.randint(0, 23):02}"  # Heure aléatoire
        dirpath = os.path.join(ROOT, instance, year, month, day, hour)
        os.makedirs(dirpath, exist_ok=True)
        fname = f"{typ}_{instance}_{day}_{hour}_{random.randint(1000,9999)}.phd"
        fpath = os.path.join(dirpath, fname)
        with open(fpath, "wb") as f:
            f.write(os.urandom(random.randint(10_000, max_file_size)))  # Taille réduite
        # set mtime to simulate transfer date
        mtime = current_date.timestamp()
        os.utime(fpath, (mtime, mtime))
        current_date += timedelta(days=1)

    # Générer des fichiers supplémentaires de manière aléatoire
    for _ in range(nb_files - ((end - start).days + 1)):  # Ajuster pour éviter les doublons
        instance = random.choice(INSTANCES)
        date = random_date(start, end)
        typ = random.choice(TYPES)
        year = date.strftime("%Y")
        month = date.strftime("%m")
        day = date.strftime("%Y%m%d")
        hour = f"{random.randint(0, 23):02}"  # Heure aléatoire
        dirpath = os.path.join(ROOT, instance, year, month, day, hour)
        os.makedirs(dirpath, exist_ok=True)
        fname = f"{typ}_{instance}_{day}_{hour}_{random.randint(1000,9999)}.phd"
        fpath = os.path.join(dirpath, fname)
        with open(fpath, "wb") as f:
            f.write(os.urandom(random.randint(10_000, max_file_size)))  # Taille réduite
        # set mtime to simulate transfer date
        mtime = date.timestamp()
        os.utime(fpath, (mtime, mtime))

if __name__ == "__main__":
    generate_files(1500, max_file_size=100_000)  # Générer 1500 fichiers avec une taille maximale de 100 KB
=======
import os
from datetime import datetime, timedelta
import random

ROOT = "heapdump"
INSTANCES = ["BADR22", "TANGER01", "CASA99"]
TYPES = ["heapdump", "javacore"]

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def generate_files(nb_files=50):
    os.makedirs(ROOT, exist_ok=True)
    start = datetime(2024, 1, 1)
    end = datetime(2025, 6, 1)
    for _ in range(nb_files):
        instance = random.choice(INSTANCES)
        date = random_date(start, end)
        typ = random.choice(TYPES)
        year = date.strftime("%Y")
        month = date.strftime("%m")
        day = date.strftime("%Y%m%d")
        dirpath = os.path.join(ROOT, instance, year, month, day)
        os.makedirs(dirpath, exist_ok=True)
        fname = f"{typ}_{instance}_{day}_{random.randint(1000,9999)}.phd"
        fpath = os.path.join(dirpath, fname)
        with open(fpath, "wb") as f:
            f.write(os.urandom(random.randint(100_000, 2_000_000)))
        # set mtime to simulate transfer date
        mtime = date.timestamp() + random.randint(0, 86400)
        os.utime(fpath, (mtime, mtime))

if __name__ == "__main__":
    generate_files(100)
>>>>>>> 3ddf6872c9a239d78f87fa35ddd7a8dd62945b57
