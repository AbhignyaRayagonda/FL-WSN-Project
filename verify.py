import os
import pandas as pd
import torch
import numpy as np
import matplotlib.pyplot as plt

print("=" * 50)
print("✅ ALL PACKAGES VERIFIED!")
print("=" * 50)

print(f"PyTorch version: {torch.__version__}")
print(f"Pandas version: {pd.__version__}")
print(f"NumPy version: {np.__version__}")
print(f"Matplotlib version: {plt.matplotlib.__version__}")

# Check if we're in the right environment
print(f"\nPython executable: {os.sys.executable}")

# Test PyTorch
x = torch.randn(3, 3)
print(f"\nPyTorch matrix shape: {x.shape}")

print("\n🎉 ENVIRONMENT IS READY FOR FEDERATED LEARNING!")
print("=" * 50)