import os
from datetime import datetime
from details import get_file_details

def search_files_by_date(root_dir, date_debut, date_fin):
    results = []
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            fpath = os.path.join(dirpath, f)
            details = get_file_details(fpath)
            try:
                date_gen = datetime.strptime(details["date_generation"], "%Y-%m-%d")
                if date_debut <= date_gen.date() <= date_fin:
                    results.append(fpath)
            except Exception:
                continue
    return results

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3:
        d1 = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
        d2 = datetime.strptime(sys.argv[2], "%Y-%m-%d").date()
        files = search_files_by_date("heapdump", d1, d2)
        for f in files:
            print(f)
    else:
        print("Usage: python search.py <date_debut:YYYY-MM-DD> <date_fin:YYYY-MM-DD>")
