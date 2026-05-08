from web3 import Web3
import json
import os
from collections import defaultdict

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
if not w3.is_connected():
    print("ERROR: Cannot connect to Ganache!")
    exit()

addresses_path = os.path.join(os.path.dirname(__file__), "addresses.json")

with open(addresses_path, "r", encoding="utf-8") as f:
    addresses = json.load(f)

coin_address = w3.to_checksum_address(addresses["coin_address"])
registry_address = w3.to_checksum_address(addresses["registry_address"])

# ====================== ABIs ======================
REGISTRY_ABI = json.loads('[{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"},{"indexed":true,"internalType":"address","name":"student","type":"address"},{"indexed":false,"internalType":"string","name":"courseName","type":"string"},{"indexed":false,"internalType":"uint256","name":"issueDate","type":"uint256"}],"name":"CertificateIssued","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateRevoked","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateUpdated","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"oldAdmin","type":"address"},{"indexed":true,"internalType":"address","name":"newAdmin","type":"address"}],"name":"OwnershipTransferred","type":"event"},{"inputs":[],"name":"admin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string[]","name":"studentNames","type":"string[]"},{"internalType":"string[]","name":"courseNames","type":"string[]"},{"internalType":"address[]","name":"studentAddresses","type":"address[]"}],"name":"batchIssueCertificates","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"","type":"uint256"}],"name":"certificates","outputs":[{"internalType":"uint256","name":"id","type":"uint256"},{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"isValid","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"courseName","type":"string"}],"name":"countCertificatesByCourse","outputs":[{"internalType":"uint256","name":"count","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getAdmin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"user","type":"address"}],"name":"isRegistered","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"}],"name":"issueCertificate","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"pause","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"paused","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"name","type":"string"}],"name":"registerUser","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"revokeCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"resume","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"totalCertificates","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"newAdmin","type":"address"}],"name":"transferOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"},{"internalType":"string","name":"newStudentName","type":"string"},{"internalType":"string","name":"newCourseName","type":"string"}],"name":"updateCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"userNames","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"verifyCertificate","outputs":[{"internalType":"string","name":"","type":"string"},{"internalType":"string","name":"","type":"string"},{"internalType":"address","name":"","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"}]')

COIN_ABI = json.loads('[{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"owner","type":"address"},{"indexed":true,"internalType":"address","name":"spender","type":"address"},{"indexed":false,"internalType":"uint256","name":"value","type":"uint256"}],"name":"Approval","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"from","type":"address"},{"indexed":true,"internalType":"address","name":"to","type":"address"},{"indexed":false,"internalType":"uint256","name":"value","type":"uint256"}],"name":"Transfer","type":"event"},{"inputs":[],"name":"admin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"},{"internalType":"address","name":"","type":"address"}],"name":"allowance","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"spender","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"approve","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"balanceOf","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"decimals","outputs":[{"internalType":"uint8","name":"","type":"uint8"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"mint","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"name","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"symbol","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"totalSupply","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"transfer","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"from","type":"address"},{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"transferFrom","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"nonpayable","type":"function"}]')

registry = w3.eth.contract(address=registry_address, abi=REGISTRY_ABI)
coin     = w3.eth.contract(address=coin_address,     abi=COIN_ABI)

ADMIN_ADDRESS  = w3.eth.accounts[0]
ADMIN_PASSWORD = "admin123"
current_account = w3.eth.accounts[1]

def send_tx(fn, sender=None):
    try:
        sender = sender or current_account
        tx = fn.build_transaction({
            "from":     sender,
            "nonce":    w3.eth.get_transaction_count(sender),
            "gas":      500000,
            "gasPrice": w3.to_wei("2", "gwei"),
        })
        tx_hash = w3.eth.send_transaction(tx)
        return w3.eth.wait_for_transaction_receipt(tx_hash)
    except Exception as e:
        print(f"  ERROR: {e}")
        return None

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pick_address(prompt="Student Address"):
    accounts = w3.eth.accounts
    print(f"\n  {prompt} — Choose an account:")
    for i, acc in enumerate(accounts):
        try:
            name = registry.functions.userNames(acc).call()
        except:
            name = ""
        label = name if name else f"Account {i+1}"
        print(f"    {i+1}. {label}  ({acc})")
    print()
    while True:
        choice = input(f"  Enter a number (1-{len(accounts)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(accounts):
            return accounts[int(choice) - 1]
        print("  Invalid number, try again.")

def admin_dashboard():
    print("\n" + "="*55)
    print("      ADMIN DASHBOARD")
    print("="*55)
    try:
        total_certs  = registry.functions.totalCertificates().call()
        total_supply = coin.functions.totalSupply().call()
        paused       = registry.functions.paused().call()
        admin        = registry.functions.getAdmin().call()
        print(f"  Admin               : {admin[:20]}...")
        print(f"  Total Certificates  : {total_certs}")
        print(f"  Total CERT Minted   : {total_supply / 10**18:.0f} CERT")
        print(f"  Contract Status     : {'PAUSED' if paused else 'ACTIVE'}")
    except:
        print("  Could not read contract data.")

    latest_block  = w3.eth.block_number
    tx_count      = 0
    sender_counts = defaultdict(int)
    for block_num in range(0, latest_block + 1):
        block = w3.eth.get_block(block_num, full_transactions=True)
        for tx in block.transactions:
            if tx["to"] and tx["to"].lower() in [registry_address.lower(), coin_address.lower()]:
                tx_count += 1
                sender_counts[tx["from"]] += 1

    print(f"  Total Transactions  : {tx_count}")
    top3 = sorted(sender_counts.items(), key=lambda x: x[1], reverse=True)[:3]
    print(f"\n  Top 3 Active Users:")
    if top3:
        for i, (addr, count) in enumerate(top3, 1):
            try:
                name = registry.functions.userNames(addr).call()
            except:
                name = ""
            label = name if name else addr[:20] + "..."
            print(f"     {i}. {label}  ({count} txs)")
    else:
        print("     No transactions yet.")
    print("="*55)

def admin_menu():
    while True:
        clear()
        admin_dashboard()
        print("\n  ADMIN MENU")
        print("  1. Issue Single Certificate")
        print("  2. Batch Issue Certificates")
        print("  3. Revoke Certificate")
        print("  4. Update Certificate")
        print("  5. Mint CERT Coins")
        print("  6. Pause Contract")
        print("  7. Resume Contract")
        print("  8. Transfer Ownership")
        print("  0. Back to Main Menu")
        print()

        choice = input("  Choose: ").strip()

        if choice == "1":
            print("\n-- Issue Single Certificate --")
            name    = input("  Student Name   : ").strip()
            course  = input("  Course Name    : ").strip()
            address = pick_address("Student Address")
            receipt = send_tx(registry.functions.issueCertificate(name, course, address), ADMIN_ADDRESS)
            print("  ✅ Certificate issued!" if receipt and receipt.status == 1 else "  ❌ Failed.")

        elif choice == "2":
            print("\n-- Batch Issue Certificates --")
            try:
                n = int(input("  How many certificates to issue? : ").strip())
                names, courses, addrs = [], [], []
                for i in range(n):
                    print(f"\n  Certificate #{i+1}:")
                    names.append(input("    Student Name : ").strip())
                    courses.append(input("    Course Name  : ").strip())
                    addrs.append(pick_address(f"    Student Address #{i+1}"))
                
                if names:
                    receipt = send_tx(registry.functions.batchIssueCertificates(names, courses, addrs), ADMIN_ADDRESS)
                    print(f"  ✅ Batch issued {len(names)} certificates!" if receipt and receipt.status == 1 else "  ❌ Failed.")
            except Exception as e:
                print(f"  ❌ Error: {e}")

        elif choice == "3":
            print("\n-- Revoke Certificate --")
            cert_id = int(input("  Certificate ID: ").strip())
            receipt = send_tx(registry.functions.revokeCertificate(cert_id), ADMIN_ADDRESS)
            print("  ✅ Certificate revoked!" if receipt and receipt.status == 1 else "  ❌ Failed.")

        elif choice == "4":
            print("\n-- Update Certificate --")
            cert_id    = int(input("  Certificate ID  : ").strip())
            new_name   = input("  New Student Name: ").strip()
            new_course = input("  New Course Name : ").strip()
            receipt = send_tx(registry.functions.updateCertificate(cert_id, new_name, new_course), ADMIN_ADDRESS)
            print("  ✅ Certificate updated!" if receipt and receipt.status == 1 else "  ❌ Failed.")

        elif choice == "5":
            print("\n-- Mint CERT Coins --")
            address = pick_address("To Address")
            amount  = int(input("  Amount    : ").strip())
            receipt = send_tx(coin.functions.mint(address, amount), ADMIN_ADDRESS)
            print(f"  ✅ Minted {amount} CERT!" if receipt and receipt.status == 1 else "  ❌ Failed.")

        elif choice == "6":
            receipt = send_tx(registry.functions.pause(), ADMIN_ADDRESS)
            print("  Contract PAUSED." if receipt and receipt.status == 1 else "  Failed.")

        elif choice == "7":
            receipt = send_tx(registry.functions.resume(), ADMIN_ADDRESS)
            print("  Contract RESUMED." if receipt and receipt.status == 1 else "  Failed.")

        elif choice == "8":
            print("\n-- Transfer Ownership --")
            new_admin = pick_address("New Admin Address")
            receipt = send_tx(registry.functions.transferOwnership(new_admin), ADMIN_ADDRESS)
            print("  Ownership transferred!" if receipt and receipt.status == 1 else "  Failed.")

        elif choice == "0":
            break
        else:
            print("  Invalid choice!")

        input("\n  Press Enter to continue...")

def user_menu(username):
    while True:
        clear()
        print("\n" + "="*55)
        print(f"  Welcome, {username}!")
        print(f"  Account: {current_account}")
        print("="*55)
        print("  1. Verify Certificate")
        print("  2. Check My Balance (CERT + ETH)")
        print("  3. Check Any Address Balance")
        print("  4. My Activity History")
        print("  0. Back")
        print()

        choice = input("  Choose: ").strip()

        if choice == "1":
            print("\n-- Verify Certificate --")
            cert_id = int(input("  Certificate ID: ").strip())
            try:
                result = registry.functions.verifyCertificate(cert_id).call()
                print(f"\n  -- Certificate #{cert_id} --")
                print(f"  Student : {result[0]}")
                print(f"  Course  : {result[1]}")
                print(f"  Address : {result[2]}")
                print(f"  Valid   : {'Yes' if result[4] else 'Revoked'}")
            except Exception as e:
                print(f"  Not found: {e}")
            input("\n  Press Enter to continue...")

        elif choice == "2":
            print("\n-- My Balance --")
            try:
                cert_bal = coin.functions.balanceOf(current_account).call()
                eth_bal  = w3.from_wei(w3.eth.get_balance(current_account), "ether")
                print(f"  CERT Balance : {cert_bal / 10**18:.0f} CERT")
                print(f"  ETH Balance  : {eth_bal:.4f} ETH")
            except Exception as e:
                print(f"  Error: {e}")
            input("\n  Press Enter to continue...")

        elif choice == "3":
            print("\n-- Check Address Balance --")
            address = pick_address("Address to check")
            try:
                cert_bal = coin.functions.balanceOf(address).call()
                eth_bal  = w3.from_wei(w3.eth.get_balance(address), "ether")
                print(f"  CERT Balance : {cert_bal / 10**18:.0f} CERT")
                print(f"  ETH Balance  : {eth_bal:.4f} ETH")
            except Exception as e:
                print(f"  Error: {e}")
            input("\n  Press Enter to continue...")

        elif choice == "4":
            print("\n-- My Activity History --")
            address = current_account
            actions = []
            sig_map = {
                w3.keccak(text="issueCertificate(string,string,address)").hex()[:8]: "Certificate Issued",
                w3.keccak(text="batchIssueCertificates(string[],string[],address[])").hex()[:8]: "Batch Issued",
                w3.keccak(text="revokeCertificate(uint256)").hex()[:8]: "Certificate Revoked",
                w3.keccak(text="updateCertificate(uint256,string,string)").hex()[:8]: "Certificate Updated",
                w3.keccak(text="registerUser(string)").hex()[:8]: "Register User",
                w3.keccak(text="mint(address,uint256)").hex()[:8]: "CERT Minted",
            }

            for block_num in range(w3.eth.block_number + 1):
                block = w3.eth.get_block(block_num, full_transactions=True)
                for tx in block.transactions:
                    action = None
                    inp = tx["input"].hex() if isinstance(tx["input"], bytes) else str(tx["input"])
                    sig = inp[2:10] if inp.startswith("0x") else inp[:8]

                    if tx["from"].lower() == address.lower():
                        action = sig_map.get(sig, "Transaction")
                    elif tx.get("to") and tx["to"].lower() == registry_address.lower():
                        if sig in sig_map and "issue" in sig_map[sig].lower():
                            action = "Certificate Received"

                    if action:
                        actions.append({"block": block_num, "action": action})

            if actions:
                print(f"\n  {'Block':<8} {'Action':<35}")
                print("  " + "-"*50)
                for a in sorted(actions, key=lambda x: x['block'], reverse=True)[:20]:
                    print(f"  {a['block']:<8} {a['action']:<35}")
            else:
                print("  No activity found yet.")
            input("\n  Press Enter to continue...")

        elif choice == "0":
            break

def register_or_login():
    try:
        is_registered = registry.functions.isRegistered(current_account).call()
    except:
        is_registered = False

    if is_registered:
        try:
            username = registry.functions.userNames(current_account).call()
        except:
            username = "User"
        print(f"\n  Welcome back, {username}!")
        return username
    else:
        print("\n  You are not registered yet.")
        name = input("  Enter your name to register: ").strip()
        if not name:
            return "Guest"
        receipt = send_tx(registry.functions.registerUser(name), current_account)
        if receipt and receipt.status == 1:
            print(f"  Registered as '{name}'!")
            return name
        else:
            print("  Registration failed. Continuing as Guest.")
            return "Guest"

def main():
    clear()
    print("\n" + "="*55)
    print("  Online Course Certificate System")
    print("   Blockchain-Powered | Project 7")
    print("="*55)

    username = register_or_login()

    while True:
        clear()
        print("\n" + "="*55)
        print(f"  Certificate System | User: {username}")
        print("="*55)
        print("  1. User Menu")
        print("  2. Admin Login ")
        print("  0. Exit")
        print()

        choice = input("  Choose: ").strip()

        if choice == "1":
            user_menu(username)
        elif choice == "2":
            password = input("  Enter Admin Password: ").strip()
            if password == ADMIN_PASSWORD:
                print("  Access granted!")
                input("  Press Enter to continue...")
                admin_menu()
            else:
                print("  Wrong password!")
                input("  Press Enter to continue...")
        elif choice == "0":
            print("\n  Goodbye!\n")
            break

if __name__ == "__main__":
    main()