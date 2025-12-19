# quick_test.py - Just check basic imports
try:
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import torch
    print("✅ ALL CORE PACKAGES WORKING!")
    print(f"Pandas: {pd.__version__}")
    print(f"PyTorch: {torch.__version__}")
except Exception as e:
    print(f"❌ Error: {e}")