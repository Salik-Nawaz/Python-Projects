import lumapi
import matplotlib.pyplot as plt

# Note: Ensure Lumerical is installed and the Python environment in VS Code is set up to use the Lumerical API.
# This may require setting the PYTHONPATH or using the Lumerical-provided Python interpreter.

# Open a new FDTD session
fdtd = lumapi.FDTD()

# Configure the FDTD simulation region for 2D
fdtd.setnamed("FDTD", "dimension", "2D X normal")  # 2D simulation in xy-plane
fdtd.setnamed("FDTD", "x span", 10e-6)            # 10 microns
fdtd.setnamed("FDTD", "y span", 10e-6)            # 10 microns
fdtd.setnamed("FDTD", "mesh accuracy", 2)         # Basic mesh accuracy

# Add a plane wave source
fdtd.addplane(name="source")
fdtd.setnamed("source", "injection axis", "y")
fdtd.setnamed("source", "direction", "forward")   # Propagate in +y direction
fdtd.setnamed("source", "x", 0)
fdtd.setnamed("source", "y", -4e-6)              # Position at y = -4 microns
fdtd.setnamed("source", "wavelength start", 1.5e-6)  # 1.5 microns
fdtd.setnamed("source", "wavelength stop", 1.6e-6)   # 1.6 microns

# Add a dielectric slab
fdtd.addrect(name="slab")
fdtd.setnamed("slab", "x min", -5e-6)
fdtd.setnamed("slab", "x max", 5e-6)
fdtd.setnamed("slab", "y min", -1e-6)
fdtd.setnamed("slab", "y max", 1e-6)             # 2-micron thick slab
fdtd.setnamed("slab", "index", 3.5)              # Refractive index 3.5

# Add power monitors
# Incident power monitor
fdtd.addpower(name="incident_monitor")
fdtd.setnamed("incident_monitor", "monitor type", "Linear X")
fdtd.setnamed("incident_monitor", "y", -2e-6)     # Before slab
fdtd.setnamed("incident_monitor", "x span", 10e-6)
fdtd.setnamed("incident_monitor", "override global monitor settings", 1)
fdtd.setnamed("incident_monitor", "use wavelength spacing", 1)
fdtd.setnamed("incident_monitor", "frequency points", 100)

# Transmitted power monitor
fdtd.addpower(name="transmitted_monitor")
fdtd.setnamed("transmitted_monitor", "monitor type", "Linear X")
fdtd.setnamed("transmitted_monitor", "y", 4e-6)   # After slab
fdtd.setnamed("transmitted_monitor", "x span", 10e-6)
fdtd.setnamed("transmitted_monitor", "override global monitor settings", 1)
fdtd.setnamed("transmitted_monitor", "use wavelength spacing", 1)
fdtd.setnamed("transmitted_monitor", "frequency points", 100)

# Run the simulation
fdtd.run()

# Retrieve results
incident_result = fdtd.getresult("incident_monitor")
transmitted_result = fdtd.getresult("transmitted_monitor")

wavelengths = incident_result["lambda"]           # Wavelength array
incident_power = incident_result["P"]             # Incident power
transmitted_power = transmitted_result["P"]       # Transmitted power

# Calculate transmission
transmission = transmitted_power / incident_power

# Plot transmission spectrum
plt.plot(wavelengths * 1e6, transmission)         # Convert to microns
plt.xlabel("Wavelength (μm)")
plt.ylabel("Transmission")
plt.title("Transmission Spectrum through Dielectric Slab")
plt.grid(True)
plt.show()