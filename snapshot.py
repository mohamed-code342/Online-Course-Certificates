from web3 import Web3
import csv
import json
import os

# ====================== Connection ======================
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
if not w3.is_connected():
    print("ERROR: Cannot connect to Ganache!")
    exit()

print("Connected to Ganache!")

# ====================== Load Addresses ======================
addresses_path = os.path.join(os.path.dirname(__file__), "addresses.json")

with open(addresses_path, "r", encoding="utf-8") as f:
    addresses = json.load(f)

coin_address = w3.to_checksum_address(addresses["coin_address"])
registry_address = w3.to_checksum_address(addresses["registry_address"])

# ====================== Load Contract ======================
COIN_ABI = json.loads('''[
    {"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"balanceOf","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"}
]''')

coin = w3.eth.contract(address=coin_address, abi=COIN_ABI)

# ====================== Get All Accounts ======================
all_accounts = set(w3.eth.accounts)

latest_block = w3.eth.block_number
for block_num in range(latest_block + 1):
    block = w3.eth.get_block(block_num, full_transactions=True)
    for tx in block.transactions:
        if tx.get("from"):
            all_accounts.add(tx["from"])
        if tx.get("to"):
            all_accounts.add(tx["to"])

print(f"Scanning {len(all_accounts)} unique accounts...")

# ====================== Build Snapshot ======================
rows = []
print("\nFetching balances...")

for addr in sorted(all_accounts):
    try:
        cert_balance = coin.functions.balanceOf(addr).call()
        eth_balance = w3.from_wei(w3.eth.get_balance(addr), 'ether')
        
        rows.append([
            addr,
            cert_balance,                    # raw number (wei-like)
            f"{eth_balance:.6f}"             # human readable
        ])
    except:
        continue

# ====================== Save to CSV ======================
csv_path = "snapshot.csv"

with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Account Address", "Certificate Coin Balance", "ETH Balance"])
    writer.writerows(rows)

print(f"\n✅ Snapshot saved successfully to: {csv_path}")
print(f"Total accounts: {len(rows)}")

# ====================== Preview ======================
print("\nPreview (First 10 accounts):")
print(f"{'Address':<45} {'CERT Balance':<15} {'ETH Balance'}")
print("-" * 75)

for row in rows[:10]:
    print(f"{row[0]:<45} {row[1]:<15} {row[2]}")

if len(rows) > 10:
    print(f"... and {len(rows)-10} more accounts")