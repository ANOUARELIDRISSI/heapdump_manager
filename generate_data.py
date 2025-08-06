import os
import gzip
import random
import csv
from datetime import datetime, timedelta
from pathlib import Path

# === Configuration ===
BASE_DIR = Path("heapdump")
NUM_INSTANCES = 2
INSTANCE_PREFIX = "BADR"
FILE_TYPES = [
    ("heapdump", ".phd.gz", 0.1, 1),    # (type, extension, min MB, max MB)
    ("javacore", ".txt.gz", 0.1, 0.5),
    ("core", ".dmp.gz", 0.2, 1)
]
FILES_PER_TYPE_PER_DAY = 2
START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2025, 7, 15)
CSV_LOG_PATH = BASE_DIR / "heapdump_index.csv"

def generate_instances(n):
    return [f"{INSTANCE_PREFIX}{i+1:02}" for i in range(n)]

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days),
                             seconds=random.randint(0, 86400))

def generate_file_name(file_type, date_obj):
    timestamp = date_obj.strftime("%Y%m%d.%H%M%S")
    pid = random.randint(10000000, 19999999)
    seq = f"{random.randint(1, 9999):04}"
    return f"{file_type}.{timestamp}.{pid}.{seq}"

def create_fake_gz_file(path, size_mb):
    # size_mb peut être flottant, donc on convertit en octets
    size_bytes = int(size_mb * 1024 * 1024)
    with gzip.open(path, 'wb') as f:
        f.write(os.urandom(size_bytes))

def create_repository():
    instances = generate_instances(NUM_INSTANCES)
    date_list = [START_DATE + timedelta(days=x)
                 for x in range((END_DATE - START_DATE).days + 1)]

    csv_data = []

    for instance in instances:
        for date_obj in date_list:
            year = date_obj.strftime("%Y")
            month = date_obj.strftime("%m")
            day_folder = date_obj.strftime("%Y%m%d")

            folder_path = BASE_DIR / instance / year / month / day_folder
            folder_path.mkdir(parents=True, exist_ok=True)

            for file_type, ext, min_size, max_size in FILE_TYPES:
                for _ in range(FILES_PER_TYPE_PER_DAY):
                    gen_time = date_obj + timedelta(
                        seconds=random.randint(0, 86400))
                    filename = generate_file_name(file_type, gen_time) + ext
                    file_path = folder_path / filename
                    file_size = round(random.uniform(min_size, max_size), 2)

                    create_fake_gz_file(file_path, file_size)

                    # Metadata for CSV
                    csv_data.append({
                        "filename": filename,
                        "instance": instance,
                        "type": file_type,
                        "path": str(file_path),
                        "generation_date": gen_time.strftime("%Y-%m-%d %H:%M:%S"),
                        "transfer_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "size_mb": file_size
                    })

                    print(f"[+] {file_path} ({file_size} MB)")

    # Save CSV
    with open(CSV_LOG_PATH, "w", newline="") as csvfile:
        fieldnames = ["filename", "instance", "type", "path",
                      "generation_date", "transfer_date", "size_mb"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(csv_data)

    print(f"\n[✓] Metadata written to {CSV_LOG_PATH}")

if __name__ == "__main__":
    create_repository()
