import numpy as np
import pandas as pd

# Make results reproducible
np.random.seed(42)

# Number of samples
N = 2000

# Material choices
polymers = ["Epoxy", "PEEK", "Nylon"]
fillers = ["CarbonFiber", "Graphene", "CNT"]

# Storage for data
data = []

# Generate dataset
for _ in range(N):
    polymer = np.random.choice(polymers)
    filler = np.random.choice(fillers)

    filler_frac = np.random.uniform(0.02, 0.60)
    temperature = np.random.uniform(120, 420)
    pressure = np.random.uniform(20, 140)
    curing_time = np.random.uniform(0.5, 6)

    tensile_strength = 40 + 120 * filler_frac + np.random.normal(0, 5)
    elastic_modulus = 1.5 + 8 * filler_frac + np.random.normal(0, 0.3)
    conductivity = 10 ** (3 * filler_frac) * np.random.uniform(0.8, 1.2)
    glass_transition_temp = 90 + 150 * filler_frac + np.random.normal(0, 4)

    data.append([
        polymer, filler, filler_frac,
        temperature, pressure, curing_time,
        tensile_strength, elastic_modulus,
        conductivity, glass_transition_temp
    ])

# Create DataFrame
columns = [
    "Polymer", "Filler", "FillerFraction",
    "Temperature_C", "Pressure_bar", "CuringTime_h",
    "TensileStrength_MPa", "ElasticModulus_GPa",
    "Conductivity_S_per_m", "GlassTransitionTemp_C"
]

df = pd.DataFrame(data, columns=columns)

# Save files
df.to_csv("polymer_composites_dataset.csv", index=False)
df.to_excel("polymer_composites_dataset.xlsx", index=False)

print("Dataset created successfully!")
print(df.head())
