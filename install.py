import subprocess
import sys

packages = ["numpy", "matplotlib"]

for package in packages:
    print(f"Installing {package}...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    print(f"{package} installed successfully!\n")

print("All packages installed. You can now run ETL.ipynb")
