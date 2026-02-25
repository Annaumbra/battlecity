# map/map_loader.py

def load_map(file_path):
    with open(file_path, "r") as file:
        lines = file.readlines()

    return [line.strip("\n") for line in lines]