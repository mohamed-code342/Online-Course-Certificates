from web3 import Web3
from solcx import compile_source, install_solc
import json, os

# ── Connect to Ganache ────────────────────────────────────────────────
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
if not w3.is_connected():
    print("ERROR: Cannot connect to Ganache! Make sure it is running on port 8545.")
    exit()

print("Connected to Ganache!")
admin = w3.eth.accounts[0]
print(f"Admin address: {admin}")

# ── Install Solidity compiler ─────────────────────────────────────────
print("\nInstalling Solidity compiler (0.8.0)...")
install_solc("0.8.0")
print("Compiler ready.")

# ── Solidity source code ──────────────────────────────────────────────
REGISTRY_SOURCE = """
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

interface ICertificateCoin {
    function mint(address to, uint256 amount) external;
}

contract CertificateRegistry {
    address public admin;
    ICertificateCoin public coin;

    constructor(address coinAddress) {
        admin = msg.sender;
        coin = ICertificateCoin(coinAddress);
    }

    modifier onlyOwner() {
        require(msg.sender == admin, "Error: Admin only!");
        _;
    }

    function getAdmin() public view returns (address) {
        return admin;
    }

    // Pause
    bool public paused = false;
    modifier whenNotPaused() {
        require(!paused, "Error: Contract is paused!");
        _;
    }

    function pause() public onlyOwner { paused = true; }
    function resume() public onlyOwner { paused = false; }

    // User Registration
    mapping(address => string) public userNames;
    mapping(address => bool) private registered;

    event UserRegistered(address indexed user, string name);

    function registerUser(string memory name) public whenNotPaused {
        require(!registered[msg.sender], "Error: Already registered!");
        require(bytes(name).length > 0, "Error: Name cannot be empty!");
        userNames[msg.sender] = name;
        registered[msg.sender] = true;
        emit UserRegistered(msg.sender, name);
    }

    function isRegistered(address user) public view returns (bool) {
        return registered[user];
    }

    // Certificate Struct & Storage
    struct Certificate {
        uint256 id;
        string studentName;
        string courseName;
        address studentAddress;
        uint256 issueDate;
        bool isValid;
    }

    mapping(uint256 => Certificate) public certificates;
    uint256 public totalCertificates;

    event CertificateIssued(uint256 indexed certId, address indexed student, string courseName, uint256 issueDate);
    event CertificateUpdated(uint256 indexed certId);
    event CertificateRevoked(uint256 indexed certId);
    event OwnershipTransferred(address indexed oldAdmin, address indexed newAdmin);

    function issueCertificate(
        string  memory studentName,
        string  memory courseName,
        address studentAddress
    ) public onlyOwner whenNotPaused returns (uint256) {
        require(bytes(studentName).length > 0, "Error: Student name required!");
        require(bytes(courseName).length  > 0, "Error: Course name required!");
        require(studentAddress != address(0),  "Error: Invalid address!");

        totalCertificates++;
        uint256 newId = totalCertificates;

        certificates[newId] = Certificate({
            id:             newId,
            studentName:    studentName,
            courseName:     courseName,
            studentAddress: studentAddress,
            issueDate:      block.timestamp,
            isValid:        true
        });

        coin.mint(studentAddress, 100 * 10**18);

        emit CertificateIssued(newId, studentAddress, courseName, block.timestamp);
        return newId;
    }

    function updateCertificate(
        uint256 certId,
        string  memory newStudentName,
        string  memory newCourseName
    ) public onlyOwner whenNotPaused {
        require(certId > 0 && certId <= totalCertificates, "Error: Certificate not found!");
        require(bytes(newStudentName).length > 0, "Error: Student name required!");
        require(bytes(newCourseName).length  > 0, "Error: Course name required!");
        certificates[certId].studentName = newStudentName;
        certificates[certId].courseName  = newCourseName;
        emit CertificateUpdated(certId);
    }

    function revokeCertificate(uint256 certId) public onlyOwner whenNotPaused {
        require(certId > 0 && certId <= totalCertificates, "Error: Certificate not found!");
        certificates[certId].isValid = false;
        emit CertificateRevoked(certId);
    }

    function batchIssueCertificates(
        string[]  memory studentNames,
        string[]  memory courseNames,
        address[] memory studentAddresses
    ) public onlyOwner whenNotPaused {
        require(studentNames.length == courseNames.length && courseNames.length == studentAddresses.length, "Error: Arrays length mismatch!");
        require(studentNames.length > 0, "Error: Empty arrays!");

        for (uint256 i = 0; i < studentNames.length; i++) {
            require(bytes(studentNames[i]).length > 0, "Error: Student name required!");
            require(bytes(courseNames[i]).length  > 0, "Error: Course name required!");
            require(studentAddresses[i] != address(0), "Error: Invalid address!");

            totalCertificates++;
            uint256 newId = totalCertificates;

            certificates[newId] = Certificate({
                id:             newId,
                studentName:    studentNames[i],
                courseName:     courseNames[i],
                studentAddress: studentAddresses[i],
                issueDate:      block.timestamp,
                isValid:        true
            });

            coin.mint(studentAddresses[i], 100 * 10**18);

            emit CertificateIssued(newId, studentAddresses[i], courseNames[i], block.timestamp);
        }
    }


    function transferOwnership(address newAdmin) public onlyOwner {
        require(newAdmin != address(0), "Error: Invalid new admin address!");
        emit OwnershipTransferred(admin, newAdmin);
        admin = newAdmin;
    }

    function verifyCertificate(uint256 certId)
        public view
        whenNotPaused
        returns (string memory, string memory, address, uint256, bool)
    {
        require(certId > 0 && certId <= totalCertificates, "Error: Certificate not found!");
        Certificate memory c = certificates[certId];
        return (c.studentName, c.courseName, c.studentAddress, c.issueDate, c.isValid);
    }

    function countCertificatesByCourse(string memory courseName)
        public view
        whenNotPaused
        returns (uint256 count)
    {
        for (uint256 i = 1; i <= totalCertificates; i++) {
            if (keccak256(bytes(certificates[i].courseName)) == keccak256(bytes(courseName))) {
                count++;
            }
        }
    }
}
"""

COIN_SOURCE = """
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract CertificateCoin {
    string public name = "Certificate Coin";
    string public symbol = "CERT";
    uint8 public decimals = 18;
    uint256 public totalSupply = 0;

    address public admin;

    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    constructor() {
        admin = msg.sender;
    }

    modifier onlyOwner() {
        require(msg.sender == admin, "Error: Admin only!");
        _;
    }

    function mint(address to, uint256 amount) public onlyOwner {
        require(to != address(0), "Error: Invalid address!");
        require(amount > 0, "Error: Amount must be greater than 0!");
        totalSupply += amount;
        balanceOf[to] += amount;
        emit Transfer(address(0), to, amount);
    }

    function transferOwnership(address newAdmin) public onlyOwner {
        require(newAdmin != address(0), "Error: Invalid address!");
        admin = newAdmin;
    }

    function transfer(address to, uint256 amount) public returns (bool) {
        require(to != address(0), "Error: Invalid address!");
        require(balanceOf[msg.sender] >= amount, "Error: Insufficient balance!");
        balanceOf[msg.sender] -= amount;
        balanceOf[to] += amount;
        emit Transfer(msg.sender, to, amount);
        return true;
    }

    function approve(address spender, uint256 amount) public returns (bool) {
        require(spender != address(0), "Error: Invalid address!");
        allowance[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;
    }

    function transferFrom(address from, address to, uint256 amount) public returns (bool) {
        require(from != address(0), "Error: Invalid address!");
        require(to != address(0), "Error: Invalid address!");
        require(balanceOf[from] >= amount, "Error: Insufficient balance!");
        require(allowance[from][msg.sender] >= amount, "Error: Allowance exceeded!");
        balanceOf[from] -= amount;
        balanceOf[to] += amount;
        allowance[from][msg.sender] -= amount;
        emit Transfer(from, to, amount);
        return true;
    }
}
"""

# ── Helper: deploy one contract ───────────────────────────────────────
def deploy(source, contract_name, *constructor_args):
    print(f"\nCompiling {contract_name}...")
    compiled = compile_source(source, solc_version="0.8.0", output_values=["abi", "bin"])
    key      = f"<stdin>:{contract_name}"
    abi      = compiled[key]["abi"]
    bytecode = compiled[key]["bin"]

    print(f"Deploying {contract_name}...")
    contract = w3.eth.contract(abi=abi, bytecode=bytecode)
    tx_hash  = contract.constructor(*constructor_args).transact({"from": admin, "gas": 3000000})
    receipt  = w3.eth.wait_for_transaction_receipt(tx_hash)
    address  = receipt.contractAddress

    print(f"  {contract_name} deployed at: {address}")
    return address, abi

# ── Deploy both contracts ─────────────────────────────────────────────
print("\n" + "="*55)
print("  DEPLOYING CONTRACTS")
print("="*55)

coin_address,     coin_abi     = deploy(COIN_SOURCE,     "CertificateCoin")
registry_address, registry_abi = deploy(REGISTRY_SOURCE, "CertificateRegistry", coin_address)

# ── Give Registry permission to mint coins ────────────────────────────
coin_contract = w3.eth.contract(address=coin_address, abi=coin_abi)
tx = coin_contract.functions.transferOwnership(registry_address).transact({"from": admin, "gas": 100000})
w3.eth.wait_for_transaction_receipt(tx)
print(f"\n  Registry granted mint permission on Coin ✓")

# ── Save addresses.json ───────────────────────────────────────────────
addresses = {
    "registry_address": registry_address,
    "coin_address":     coin_address
}

script_dir    = os.path.dirname(os.path.abspath(__file__))
addresses_path = os.path.join(script_dir, "addresses.json")

with open(addresses_path, "w") as f:
    json.dump(addresses, f, indent=2)

print(f"\naddresses.json updated!")
print(f"  Registry : {registry_address}")
print(f"  Coin     : {coin_address}")

print("\n" + "="*55)
print("  DONE! Now run seed.py to add demo data.")
print("="*55)