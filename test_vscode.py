import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("🎉 VS Code Setup Successful!")
print(f"NumPy version: {np.__version__}")
print(f"Pandas version: {pd.__version__}")

# Create sample data
data = {
    'Sensor': ['Temp', 'Humidity', 'Pressure', 'Light', 'Motion'],
    'Values': [25.4, 65.2, 1013.2, 450, 0.8]
}
df = pd.DataFrame(data)
print("\n📊 Sample Sensor Data:")
print(df)

# Create a simple plot
plt.figure(figsize=(8, 4))
plt.bar(df['Sensor'], df['Values'], color='skyblue')
plt.title('Sample Sensor Readings')
plt.ylabel('Values')
plt.xlabel('Sensor Type')
plt.grid(True, alpha=0.3)

# Save the plot
plt.savefig('results/first_plot.png', dpi=100)
print("\n✅ Plot saved to 'results/first_plot.png'")
print("\n🚀 Ready for Federated Learning Project!")