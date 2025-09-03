import pandas as pd
import matplotlib.pyplot as plt
import os
import re


def load_dektak_file(filepath):


    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    # Find where numerical data starts
    data_start_idx = None
    pattern = re.compile(r"^-?\d+(\.\d+)?,\s*-?\d+(\.\d+)?")

    for idx, line in enumerate(lines):
        if pattern.match(line.strip()):
            data_start_idx = idx
            break

    if data_start_idx is None:
        raise ValueError("Data start not found automatically! Please check the file manually.")

    # Load data
    data = pd.read_csv(filepath, skiprows=data_start_idx, header=None)

    # Only keep first two columns
    data = data.iloc[:, :2]

    # Rename columns
    data.columns = ["Position (µm)", "Height (nm)"]

    return data


file_path = add your file path here  # e.g., 'path/to/your/dektak_file.txt'

if os.path.exists(file_path):
    data = load_dektak_file(file_path)

    plt.figure(figsize=(10, 6))
    plt.plot(data["Position (µm)"], data["Height (nm)"], label="Etch Profile")
    plt.xlabel("Scan Length (µm)")
    plt.ylabel("Etch Depth (nm)")
    plt.title("Etching Profile from Dektakxt")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
else:
    print("File doesn't exist.")
