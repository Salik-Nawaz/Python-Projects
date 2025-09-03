import pandas as pd
import matplotlib.pyplot as plt
import os

file_path = add your file path here

if os.path.exists(file_path):
    # Read file first to see the lines
    with open(file_path, 'r') as f:
        lines = f.readlines()

    # Print first 20 lines to understand where real data starts
    for idx, line in enumerate(lines[:20]):
        print(idx, ":", line.strip())

    # Manually check where the data starts
    # In your file, real data starts after metadata (around line 11 or 12)

    # Let's assume real data starts at line 11 (you may need to adjust +1 if header exists)
    #skip_lines = 22

    # Now read the data
    data = pd.read_csv(file_path, skiprows=22)

    print("\nFirst 5 rows of data:")
    print(data.head())
    print("\nColumn names:", data.columns.tolist())

    # Now plot
    plt.figure(figsize=(10,6))
    plt.plot(data.iloc[:, 0], data.iloc[:, 1], label="Etching Profile", color="blue")
    plt.xlabel("Scan Length (µm)")
    plt.ylabel("Etch Depth (nm)")
    plt.title("Etching Profile from Dektakxt")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

else:
    print("File doesn't exist")
