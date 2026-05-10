from web3 import Web3
import os

print("="*70)
print("     CertChain - Launching GUI")
print("="*70)

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    print("❌ Ganache is not running or cannot connect!")
    print(" Ganache port 8545")
    input("\nPress Enter to exit...")
    exit()

print("✅ Ganache connected successfully!")
print("🚀 Launching GUI...\n")

# Use virtual environment python for gui.py
import subprocess
subprocess.run(['c:/Users/maham/Downloads/Online Course Certificates/.venv/Scripts/python.exe', 'gui.py'])