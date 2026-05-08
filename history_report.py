from web3 import Web3
import json
import os
from collections import defaultdict

# ====================== Connection ======================
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
if not w3.is_connected():
    print("ERROR: Cannot connect to Ganache!")
    exit()

# ====================== Load Addresses ======================
addresses_path = os.path.join(os.path.dirname(__file__), "addresses.json")
with open(addresses_path, "r", encoding="utf-8") as f:
    addresses = json.load(f)

registry_address = w3.to_checksum_address(addresses["registry_address"])

# ====================== Contract ======================
REGISTRY_ABI = json.loads('...')  

registry = w3.eth.contract(address=registry_address, abi=REGISTRY_ABI)

print("\n" + "="*65)
print("     DATA HISTORY REPORT — Certificates by Course")
print("="*65)

course_counts = defaultdict(int)
revoked_counts = defaultdict(int)

try:
    total = registry.functions.totalCertificates().call()
    print(f"Total certificates ever issued: {total}\n")

    for i in range(1, total + 1):
        cert = registry.functions.certificates(i).call()
        course_name = cert[2]          # courseName
        is_valid    = cert[5]          # isValid

        course_counts[course_name] += 1
        
        if not is_valid:
            revoked_counts[course_name] += 1

    print(f"  {'Course Name':<35} {'Issued':<8} {'Valid':<8} {'Revoked'}")
    print("  " + "-"*65)

    for course, issued in sorted(course_counts.items(), key=lambda x: x[1], reverse=True):
        revoked = revoked_counts[course]
        valid = issued - revoked
        print(f"  {course:<35} {issued:<8} {valid:<8} {revoked}")

except Exception as e:
    print(f"Error reading certificates: {e}")

print("="*65)
print(f"  Total Courses: {len(course_counts)}")
print(f"  Total Certificates Issued: {total}")
print("="*65)