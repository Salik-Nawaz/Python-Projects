import pandas as pd
import matplotlib.pyplot as plt
import os

file_path = add file path here

if os.path.exists(file_path):
    # Read file first to see the lines
    with open(file_path, 'r') as f:
        lines = f.readlines()


    for idx, line in enumerate(lines[:20]):
        print(idx, ":", line.strip())




    skip_lines = 22


    data = pd.read_csv(file_path, skiprows=skip_lines)

    print("\nFirst 5 rows of data:")
    print(data.head())
    print("\nColumn names:", data.columns.tolist())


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
