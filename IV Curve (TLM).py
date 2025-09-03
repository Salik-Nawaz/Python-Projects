import pandas as pd
import matplotlib.pyplot as plt
import os

#if os.path.exists(file_path):
    # Read file first to see the lines
    #with open(file_path, 'r') as f:
        #lines = f.readlines()
data = pd.read_csv("3-10.csv")
plt.figure(figsize=(8,5))
plt.plot(data["VK"], data["IK"], marker='o')
plt.title("IV Curve between two blocks")
plt.xlabel("Voltage (V)")
plt.ylabel("Current (mA)")
plt.grid(True)
plt.show()

#else:
#    print("File doesn't exist")
#data = pd.read_csv("dbr_reflectance.csv")

#plt.figure(figsize=(8,5))
#plt.plot(data["Wavelength"], data["Reflectance"], marker='o')
#plt.title("Reflectance Spectrum for a DBR")
#plt.xlabel("Wavelength (nm)")
#plt.ylabel("Reflectance (%)")
#plt.grid(True)
#plt.show()