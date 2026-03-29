import pandas as pd
import numpy as np

days = 365

data = pd.DataFrame({
    "day": range(days),
    "temperature": np.random.randint(25, 40, days),
    "rainfall": np.random.randint(0, 20, days),
    "occupancy": np.random.randint(200, 1000, days),
})

data["water_demand"] = (
    data["temperature"] * 10 +
    data["occupancy"] * 2 -
    data["rainfall"] * 5 +
    np.random.randint(-50, 50, days)
)

data.to_csv("data/water_data.csv", index=False)
print("Dataset created!")