from web3 import Web3
import json
import os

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

# ====================== Accounts ======================
ORIGINAL_ADMIN = registry.functions.getAdmin().call()   # ✅ Correct
all_accounts = w3.eth.accounts
NEW_ADMIN = next(a for a in all_accounts if a.lower() != ORIGINAL_ADMIN.lower())

print(f"\n  Original Admin : {ORIGINAL_ADMIN}")
print(f"  New Admin      : {NEW_ADMIN}")

def send_tx(fn, sender):
    try:
        tx = fn.build_transaction({
            "from": sender,
            "nonce": w3.eth.get_transaction_count(sender),
            "gas": 400000,
            "gasPrice": w3.to_wei("2", "gwei"),
        })
        tx_hash = w3.eth.send_transaction(tx)
        return w3.eth.wait_for_transaction_receipt(tx_hash)
    except Exception as e:
        print(f"    Exception: {e}")
        return None

print("\n" + "="*70)
print("     ADMIN OWNERSHIP TRANSFER TEST")
print("="*70)

results = {}

# STEP 1: Original Admin Action
print(f"\n[STEP 1] Original Admin issues a certificate...")
receipt = send_tx(
    registry.functions.issueCertificate("Test Student", "Test Course", all_accounts[2]), 
    ORIGINAL_ADMIN
)
results["Original admin can act"] = receipt is not None and receipt.status == 1
print("  ✅ Success" if results["Original admin can act"] else "  ❌ Failed")

# STEP 2: Transfer Ownership
print(f"\n[STEP 2] Transferring ownership to {NEW_ADMIN[:8]}...")
receipt = send_tx(registry.functions.transferOwnership(NEW_ADMIN), ORIGINAL_ADMIN)
transfer_success = receipt is not None and receipt.status == 1
results["Ownership transferred"] = transfer_success
print("  ✅ Transferred" if transfer_success else "  ❌ Failed")

# STEP 3: Old Admin should be blocked
print(f"\n[STEP 3] Original Admin tries to issue (should FAIL)...")
receipt = send_tx(
    registry.functions.issueCertificate("Hacker", "Fake", all_accounts[3]), 
    ORIGINAL_ADMIN
)
blocked = receipt is None or receipt.status == 0
results["Original admin is blocked"] = blocked
print("  ✅ Blocked correctly" if blocked else "  ❌ Still has access!")

# STEP 4: New Admin should work
print(f"\n[STEP 4] New Admin issues a certificate...")
receipt = send_tx(
    registry.functions.issueCertificate("Valid Student", "Solidity 101", all_accounts[4]), 
    NEW_ADMIN
)
results["New admin can act"] = receipt is not None and receipt.status == 1
print("  ✅ Success" if results["New admin can act"] else "  ❌ Failed")

# ====================== SUMMARY ======================
print("\n" + "="*70)
print("                          FINAL SUMMARY")
print("="*70)

for desc, passed in results.items():
    print(f"  {'✅ PASS' if passed else '❌ FAIL'}   {desc}")

score = sum(results.values())
print(f"\n  Score: {score}/{len(results)} tests passed")
print("="*70)