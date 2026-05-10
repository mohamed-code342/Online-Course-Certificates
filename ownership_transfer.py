from web3 import Web3
import json
import os

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
if not w3.is_connected():
    print("ERROR: Cannot connect to Ganache!")
    exit()

addresses_path = os.path.join(os.path.dirname(__file__), "addresses.json")
with open(addresses_path, "r", encoding="utf-8") as f:
    addresses = json.load(f)

registry_address = w3.to_checksum_address(addresses["registry_address"])
coin_address = w3.to_checksum_address(addresses["coin_address"])

REGISTRY_ABI = json.loads('[{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"},{"indexed":true,"internalType":"address","name":"student","type":"address"},{"indexed":false,"internalType":"string","name":"courseName","type":"string"},{"indexed":false,"internalType":"uint256","name":"issueDate","type":"uint256"}],"name":"CertificateIssued","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateRevoked","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateUpdated","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"oldAdmin","type":"address"},{"indexed":true,"internalType":"address","name":"newAdmin","type":"address"}],"name":"OwnershipTransferred","type":"event"},{"inputs":[],"name":"admin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string[]","name":"studentNames","type":"string[]"},{"internalType":"string[]","name":"courseNames","type":"string[]"},{"internalType":"address[]","name":"studentAddresses","type":"address[]"}],"name":"batchIssueCertificates","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"","type":"uint256"}],"name":"certificates","outputs":[{"internalType":"uint256","name":"id","type":"uint256"},{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"isValid","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"courseName","type":"string"}],"name":"countCertificatesByCourse","outputs":[{"internalType":"uint256","name":"count","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getAdmin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"user","type":"address"}],"name":"isRegistered","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"}],"name":"issueCertificate","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"pause","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"paused","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"name","type":"string"}],"name":"registerUser","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"revokeCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"resume","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"totalCertificates","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"newAdmin","type":"address"}],"name":"transferOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"},{"internalType":"string","name":"newStudentName","type":"string"},{"internalType":"string","name":"newCourseName","type":"string"}],"name":"updateCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"userNames","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"verifyCertificate","outputs":[{"internalType":"string","name":"","type":"string"},{"internalType":"string","name":"","type":"string"},{"internalType":"address","name":"","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"}]')

COIN_ABI = json.loads("""
[
  {
    "inputs": [],
    "name": "admin",
    "outputs": [
      {
        "internalType": "address",
        "name": "",
        "type": "address"
      }
    ],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      {
        "internalType": "address",
        "name": "newAdmin",
        "type": "address"
      }
    ],
    "name": "transferOwnership",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  }
]
""")

registry = w3.eth.contract(address=registry_address, abi=REGISTRY_ABI)
coin = w3.eth.contract(address=coin_address, abi=COIN_ABI)

ORIGINAL_ADMIN = registry.functions.getAdmin().call()
COIN_ADMIN = coin.functions.admin().call()

all_accounts = w3.eth.accounts
NEW_ADMIN = next(a for a in all_accounts if a.lower() != ORIGINAL_ADMIN.lower())

print(f"Registry Admin : {ORIGINAL_ADMIN}")
print(f"Coin Admin     : {COIN_ADMIN}")
print(f"New Admin      : {NEW_ADMIN}")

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
        print(f"Exception: {e}")
        return None

r1 = send_tx(
    registry.functions.transferOwnership(NEW_ADMIN),
    ORIGINAL_ADMIN
)

r2 = send_tx(
    coin.functions.transferOwnership(NEW_ADMIN),
    COIN_ADMIN
)

print("Registry transfer:", "Success" if r1 and r1.status == 1 else "Failed")
print("Coin transfer:", "Success" if r2 and r2.status == 1 else "Failed")

print("Registry Admin Now:", registry.functions.getAdmin().call())
print("Coin Admin Now:", coin.functions.admin().call())