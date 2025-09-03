import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
from pandas import pivot_table

#data = pd.read_csv("dbr_reflectance.csv")

#plt.figure(figsize=(8,5))
#plt.plot(data["Wavelength"], data["Reflectance"], marker='o')
#plt.title("Reflectance Spectrum for a DBR")
#plt.xlabel("Wavelength (nm)")
#plt.ylabel("Reflectance (%)")
#plt.grid(True)
#plt.show()

#max_reflectance = data["Reflectance"].max()
#wavelength_at_max = data["Wavelength"][data["Reflectance"].idxmax()]
#print(f"Maximum Reflectance = {max_reflectance}% at {wavelength_at_max} nm")


#field = np.loadtxt("field_profile.csv", delimiter=",")
#plt.figure(figsize = (6,6))
#plt.imshow(field, cmap = "hot", interpolation = "nearest")
#plt.colorbar(label = "Optical Intensity (a. u.)")
#plt.title("Optical Field Intensity Profile")
#plt.xlabel("X Position")
#plt.ylabel("Y Position")
#plt.show()

#max_field = field.max()
#max_position = np.unravel_index(np.argmax(field), field.shape)
#print(f"Maximum intensity = {max_field} at position {max_position}")


data = pd.read_csv("comsol_exported_field.csv")
data.columns = data.columns.str.strip()

print(data.columns.tolist())

#data = pd.read_csv('comsol_exported_field.csv', encoding='cp1252')
#data.columns = data.columns.str.encode('latin1').str.decode('utf-8')
pivot = data.pivot(index = "y (µm)", columns = "x (µm)", values = "|Ez|² (V/m)²")

plt.figure(figsize = (8,6))
plt.imshow(pivot, cmap = "inferno", origin = "lower", extent = [pivot.columns.min(), pivot.columns.max(), pivot.index.min(), pivot.index.max()])
plt.colorbar(label = "|Ez|² (V/m)²")
plt.title("VCSEL Mode Profile")
plt.xlabel("x (µm)")
plt.ylabel("y (µm)")
plt.show()