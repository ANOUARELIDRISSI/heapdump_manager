import os

def list_files(root_dir):
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            print(os.path.join(dirpath, f))

if __name__ == "__main__":
    list_files("heapdump")
