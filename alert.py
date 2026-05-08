from web3 import Web3
import json, os, time

# ── Connect ───────────────────────────────────────────────────────────
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
if not w3.is_connected():
    print("ERROR: Cannot connect to Ganache!")
    exit()

addresses_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "addresses.json")
with open(addresses_path, "r", encoding="utf-8") as f:
    addresses = json.load(f)

registry_address = w3.to_checksum_address(addresses["registry_address"])
coin_address     = w3.to_checksum_address(addresses["coin_address"])

REGISTRY_ABI = json.loads('[{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"},{"indexed":true,"internalType":"address","name":"student","type":"address"},{"indexed":false,"internalType":"string","name":"courseName","type":"string"},{"indexed":false,"internalType":"uint256","name":"issueDate","type":"uint256"}],"name":"CertificateIssued","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateRevoked","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateUpdated","type":"event"}]')

registry = w3.eth.contract(address=registry_address, abi=REGISTRY_ABI)

# ── Start polling ─────────────────────────────────────────────────────
last_block = w3.eth.block_number

print("=" * 55)
print("  LIVE ALERT SYSTEM — Certificate Registry")
print("  Listening for blockchain events...")
print("  Press Ctrl+C to stop.")
print("=" * 55)

while True:
    try:
        current_block = w3.eth.block_number

        if current_block > last_block:
            for block_num in range(last_block + 1, current_block + 1):
                block = w3.eth.get_block(block_num, full_transactions=True)

                for tx in block.transactions:
                    if tx["to"] is None:
                        continue

                    if tx["to"].lower() == registry_address.lower():
                        receipt = w3.eth.get_transaction_receipt(tx["hash"])
                        if receipt.status != 1:
                            continue

                        # Check which function was called
                        input_hex = tx["input"].hex() if isinstance(tx["input"], bytes) else tx["input"]

                        issued_sig  = w3.keccak(text="issueCertificate(string,string,address)").hex()[:8]
                        batch_sig   = w3.keccak(text="batchIssueCertificates(string[],string[],address[])").hex()[:8]
                        revoke_sig  = w3.keccak(text="revokeCertificate(uint256)").hex()[:8]
                        verify_sig  = w3.keccak(text="verifyCertificate(uint256)").hex()[:8]
                        update_sig  = w3.keccak(text="updateCertificate(uint256,string,string)").hex()[:8]

                        if input_hex[2:10] in (issued_sig, batch_sig):
                            print(f"\n  [ALERT] ALERT: A certificate was just issued or verified!")
                            print(f"          Block : {block_num}")
                            print(f"          From  : {tx['from'][:20]}...")
                        elif input_hex[2:10] == revoke_sig:
                            print(f"\n  [ALERT] ALERT: A certificate was just revoked!")
                            print(f"          Block : {block_num}")
                        elif input_hex[2:10] == update_sig:
                            print(f"\n  [ALERT] ALERT: A certificate was just updated!")
                            print(f"          Block : {block_num}")

            last_block = current_block

        time.sleep(2)

    except KeyboardInterrupt:
        print("\n\n  Alert system stopped.")
        break
    except Exception as e:
        print(f"  Error: {e}")
        time.sleep(2)