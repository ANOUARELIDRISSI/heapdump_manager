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
