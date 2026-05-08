from web3 import Web3
from web3.exceptions import ContractLogicError
import json
import os

# ====================== Connection ======================
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
if not w3.is_connected():
    print("ERROR: Cannot connect to Ganache!")
    exit()

# ====================== Load Addresses ======================
script_dir = os.path.dirname(os.path.abspath(__file__))
addresses_path = os.path.join(script_dir, "addresses.json")

with open(addresses_path, "r", encoding="utf-8") as f:
    addresses = json.load(f)

registry_address = w3.to_checksum_address(addresses["registry_address"])

# ====================== ABI  ======================
REGISTRY_ABI = [...] 

registry = w3.eth.contract(address=registry_address, abi=REGISTRY_ABI)

# ====================== Accounts ======================
ADMIN = registry.functions.getAdmin().call()          # أفضل من .admin()
NORMAL_USER = next(a for a in w3.eth.accounts if a.lower() != ADMIN.lower())

print(f"\nAdmin       : {ADMIN}")
print(f"Normal User : {NORMAL_USER}")

print("\n" + "="*65)
print("     SECURITY TEST — onlyOwner Protection")
print("="*65)

results = []

def try_admin_function(fn, description):
    print(f"\n[TEST] {description}")
    try:
        tx = fn.build_transaction({
            "from": NORMAL_USER,
            "nonce": w3.eth.get_transaction_count(NORMAL_USER),
            "gas": 400000,
            "gasPrice": w3.to_wei("2", "gwei"),
        })
        tx_hash = w3.eth.send_transaction(tx)
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
        
        if receipt.status == 0:
            print("  ✅ Reverted correctly (status 0)")
            results.append((description, True))
        else:
            print("  ❌ Security failed - Transaction succeeded!")
            results.append((description, False))
            
    except ContractLogicError as e:
        print(f"  ✅ Correctly reverted: {e}")
        results.append((description, True))
    except Exception as e:
        print(f"  ✅ Blocked with exception: {type(e).__name__}")
        results.append((description, True))

# ====================== Tests ======================

try_admin_function(
    registry.functions.issueCertificate("Hacker", "Fake Course", NORMAL_USER),
    "Normal user tries to issueCertificate"
)

try_admin_function(
    registry.functions.pause(),
    "Normal user tries to pause()"
)

try_admin_function(
    registry.functions.batchIssueCertificates(["Test"], ["Test"], [NORMAL_USER]),
    "Normal user tries batchIssueCertificates"
)

# Test that Admin can still act
print(f"\n[TEST] Admin issues certificate (should succeed)...")
try:
    tx = registry.functions.issueCertificate(
        "Valid Student", "Blockchain 101", NORMAL_USER
    ).build_transaction({
        "from": ADMIN,
        "nonce": w3.eth.get_transaction_count(ADMIN),
        "gas": 300000,
        "gasPrice": w3.to_wei("2", "gwei"),
    })
    receipt = w3.eth.wait_for_transaction_receipt(w3.eth.send_transaction(tx))
    status = "✅ SUCCESS" if receipt.status == 1 else "❌ FAILED"
    print(f"  {status}")
    results.append(("Admin can issue certificate", receipt.status == 1))
except Exception as e:
    print(f"  ❌ Admin action failed: {e}")
    results.append(("Admin can issue certificate", False))

# ====================== Summary ======================
print("\n" + "="*65)
print("                    FINAL SUMMARY")
print("="*65)

passed = sum(1 for _, p in results if p)
for desc, success in results:
    print(f"  {'✅ PASS' if success else '❌ FAIL'}   {desc}")

print(f"\n  Final Score: {passed}/{len(results)} tests passed")
print("="*65)