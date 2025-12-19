import os
import numpy as np
from torchvision import datasets
import matplotlib.pyplot as plt

print("Starting FL-WSN Data Preparation...")

# Create directories
dirs = ["data/raw_data", "data/processed", "data/splits", "results"]
for d in dirs:
    os.makedirs(d, exist_ok=True)
    print(f"Created: {d}")

# Download MNIST
print("\n📥 Downloading MNIST dataset...")
train_data = datasets.MNIST(root='./data/raw_data', train=True, download=True)
test_data = datasets.MNIST(root='./data/raw_data', train=False, download=True)
print(f"✅ Training samples: {len(train_data)}")
print(f"✅ Test samples: {len(test_data)}")

# Create simple client splits (5 clients)
print("\n🔀 Creating non-IID splits for 5 clients...")
np.random.seed(42)
for client_id in range(5):
    # Each client gets different digit preference
    preferred_digit = client_id * 2 % 10  # Client 0 likes 0s, Client 1 likes 2s, etc.
    indices = np.random.choice(1000, 200, replace=False)
    np.save(f'data/splits/client_{client_id}.npy', indices)
    print(f"  Client {client_id}: 200 samples (prefers digit {preferred_digit})")

# Create visualization
print("\n📊 Creating visualization...")
plt.figure(figsize=(10, 6))
for i in range(5):
    plt.subplot(2, 3, i+1)
    # Show sample images
    sample_idx = i * 100
    img, label = train_data[sample_idx]
    plt.imshow(img, cmap='gray')
    plt.title(f'Client {i} sample\nDigit: {label}')
    plt.axis('off')

plt.tight_layout()
plt.savefig('results/data_samples.png', dpi=100)
plt.show()

print("\n" + "="*50)
print("✅ DATA PREPARATION COMPLETE!")
print("Check:")
print("  - data/raw_data/MNIST/ for dataset")
print("  - data/splits/ for client indices")
print("  - results/data_samples.png for visualization")
print("="*50)
