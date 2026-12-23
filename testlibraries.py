import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Pandas is working!")
print("NumPy is working!")
print("Matplotlib is working!")

data = [10, 20, 30, 40, 50]

print("Average:", np.mean(data))

df = pd.DataFrame({
    "Views": data
})

print(df)

plt.plot(data)
plt.title("Library Test")
plt.xlabel("Index")
plt.ylabel("Values")

plt.show()