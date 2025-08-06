import os

def get_total_size(root_dir):
    total = 0
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            total += os.path.getsize(fp)
    return total

if __name__ == "__main__":
    print("Taille totale (octets):", get_total_size("heapdump"))
