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

coin_address = w3.to_checksum_address(addresses["coin_address"])
registry_address = w3.to_checksum_address(addresses["registry_address"])

# ====================== Full ABIs ======================
REGISTRY_ABI = json.loads('[{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"},{"indexed":true,"internalType":"address","name":"student","type":"address"},{"indexed":false,"internalType":"string","name":"courseName","type":"string"},{"indexed":false,"internalType":"uint256","name":"issueDate","type":"uint256"}],"name":"CertificateIssued","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateRevoked","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateUpdated","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"oldAdmin","type":"address"},{"indexed":true,"internalType":"address","name":"newAdmin","type":"address"}],"name":"OwnershipTransferred","type":"event"},{"inputs":[],"name":"admin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string[]","name":"studentNames","type":"string[]"},{"internalType":"string[]","name":"courseNames","type":"string[]"},{"internalType":"address[]","name":"studentAddresses","type":"address[]"}],"name":"batchIssueCertificates","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"","type":"uint256"}],"name":"certificates","outputs":[{"internalType":"uint256","name":"id","type":"uint256"},{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"isValid","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"courseName","type":"string"}],"name":"countCertificatesByCourse","outputs":[{"internalType":"uint256","name":"count","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getAdmin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"user","type":"address"}],"name":"isRegistered","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"}],"name":"issueCertificate","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"pause","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"paused","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"name","type":"string"}],"name":"registerUser","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"revokeCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"resume","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"totalCertificates","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"newAdmin","type":"address"}],"name":"transferOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"},{"internalType":"string","name":"newStudentName","type":"string"},{"internalType":"string","name":"newCourseName","type":"string"}],"name":"updateCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"userNames","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"verifyCertificate","outputs":[{"internalType":"string","name":"","type":"string"},{"internalType":"string","name":"","type":"string"},{"internalType":"address","name":"","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"}]')

COIN_ABI = json.loads('[{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"owner","type":"address"},{"indexed":true,"internalType":"address","name":"spender","type":"address"},{"indexed":false,"internalType":"uint256","name":"value","type":"uint256"}],"name":"Approval","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"from","type":"address"},{"indexed":true,"internalType":"address","name":"to","type":"address"},{"indexed":false,"internalType":"uint256","name":"value","type":"uint256"}],"name":"Transfer","type":"event"},{"inputs":[],"name":"admin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"},{"internalType":"address","name":"","type":"address"}],"name":"allowance","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"spender","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"approve","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"balanceOf","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"decimals","outputs":[{"internalType":"uint8","name":"","type":"uint8"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"mint","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"name","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"symbol","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"totalSupply","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"transfer","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"from","type":"address"},{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"transferFrom","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"nonpayable","type":"function"}]')

registry = w3.eth.contract(address=registry_address, abi=REGISTRY_ABI)
coin     = w3.eth.contract(address=coin_address,     abi=COIN_ABI)

admin = w3.eth.accounts[0]

def send_tx(fn, sender=None):
    sender = sender or admin
    tx = fn.build_transaction({
        "from": sender,
        "nonce": w3.eth.get_transaction_count(sender),
        "gas": 600000,
        "gasPrice": w3.to_wei("2", "gwei"),
    })
    tx_hash = w3.eth.send_transaction(tx)
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    return receipt

print("=" * 60)
print("          AUTO SETUP + SEEDING DEMO DATA")
print("=" * 60)

# ====================== Seed Data ======================
students = [
    ("Ali",   "Python101",     w3.eth.accounts[1]),
    ("Sara",  "Java101",       w3.eth.accounts[2]),
    ("Nour",  "Web Development", w3.eth.accounts[3]),
    ("Omar",  "Python101",     w3.eth.accounts[4]),
    ("Layla", "AI & Machine Learning", w3.eth.accounts[5]),
    ("Ahmed", "Blockchain Basics", w3.eth.accounts[6]),
]

print("\n1. Registering Users...")
for name, _, acc in students:
    try:
        receipt = send_tx(registry.functions.registerUser(name), acc)
        print(f"   ✅ Registered: {name}")
    except Exception as e:
        print(f"   ❌ Failed to register {name}: {e}")

print("\n2. Issuing Certificates...")
for name, course, acc in students:
    try:
        receipt = send_tx(registry.functions.issueCertificate(name, course, acc))
        print(f"   ✅ Issued: {name} - {course}")
    except Exception as e:
        print(f"   ❌ Failed to issue certificate for {name}: {e}")

print("\n3. Minting Certificate Coins to Students...")
for _, _, acc in students:
    try:
        receipt = send_tx(coin.functions.mint(acc, w3.to_wei(100, 'ether')))
        print(f"   ✅ Minted 100 CERT to {acc[:8]}...")
    except Exception as e:
        print(f"   ❌ Minting failed: {e}")

# ====================== Final Summary ======================
total_certs = registry.functions.totalCertificates().call()
total_coins = coin.functions.totalSupply().call()

print("\n" + "="*60)
print("                  SETUP COMPLETED!")
print("="*60)
print(f"  Total Certificates : {total_certs}")
print(f"  Total CERT Minted  : {total_coins / 10**18:.0f}")
print(f"  Admin Address      : {admin}")
print("="*60)
print("\n  Project is ready for testing!")