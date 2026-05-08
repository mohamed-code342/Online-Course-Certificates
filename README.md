# Online Course Certificates

[![Solidity](https://img.shields.io/badge/Solidity-0.8.0-blue.svg)](https://soliditylang.org/)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![Web3.py](https://img.shields.io/badge/Web3.py-6.0+-orange.svg)](https://web3py.readthedocs.io/)

CertChain is a decentralized certificate registry system built on Ethereum blockchain, designed to securely issue, verify, and manage digital certificates for online courses. The system combines smart contracts for immutable record-keeping with a user-friendly Python GUI for administration and verification.

## 🎯 Overview

CertChain addresses the challenges of certificate fraud and verification in online education by leveraging blockchain technology. Each certificate is recorded on the Ethereum blockchain with cryptographic proof, making it tamper-proof and easily verifiable by third parties.

The system includes:
- **Certificate Registry Contract**: Manages certificate issuance, updates, and revocation
- **Certificate Coin (CERT)**: ERC-20 compatible token for rewarding achievements
- **Admin Dashboard**: GUI and CLI tools for certificate management
- **Verification Portal**: Public verification of certificate authenticity

## ✨ Features

### Core Functionality
- 🔐 **Secure Certificate Issuance**: Admin-controlled certificate creation with blockchain immutability
- ✅ **Instant Verification**: Public verification of certificates without central authority
- 🚫 **Certificate Revocation**: Ability to revoke compromised or invalid certificates
- 🔄 **Certificate Updates**: Modify certificate details when necessary
- 👥 **User Registration**: Student registration system with address mapping
- 🪙 **Token Rewards**: Mint Certificate Coins (CERT) for completed courses

### Administrative Features
- 🖥️ **Graphical User Interface**: Modern dark-themed Tkinter GUI for easy management
- 📊 **Admin Dashboard**: Command-line dashboard with statistics and batch operations
- 📈 **Analytics**: Certificate counts by course, total issued certificates
- ⏸️ **Pause/Resume**: Emergency stop functionality for contract operations
- 🔑 **Ownership Transfer**: Secure admin role transfer

### Security & Reliability
- 🛡️ **Access Control**: Only admin can issue/modify certificates
- 📝 **Event Logging**: All operations logged on blockchain for audit trails
- 🔍 **Input Validation**: Comprehensive validation for all contract functions
- 🧪 **Test Scripts**: Security testing and validation scripts

## 🛠️ Technologies Used

### Blockchain Layer
- **Solidity 0.8.0**: Smart contract development
- **Ethereum**: Blockchain platform for immutable records
- **Ganache**: Local Ethereum testnet for development

### Backend
- **Python 3.8+**: Core application logic
- **Web3.py**: Ethereum blockchain interaction
- **solcx**: Solidity compiler integration

### Frontend/GUI
- **Tkinter**: Native Python GUI framework
- **ttkthemes**: Enhanced styling for modern appearance

### Development Tools
- **pip**: Python package management
- **Git**: Version control
- **JSON**: Configuration and ABI storage

## 📁 Project Structure

```
Online Course Certificates/
├── 📄 README.md                    # Project documentation
├── 📄 requirements.txt             # Python dependencies
├── 📄 addresses.json               # Deployed contract addresses
├── 📄 snapshot.csv                 # Account balance snapshot
├── 📁 .git/                        # Git repository
├── 📁 .venv/                       # Python virtual environment
├── 📄 CertificateRegistry.sol      # Main certificate management contract
├── 📄 CertificateCoin.sol          # ERC-20 token contract
├── 🐍 start.py                     # Application launcher
├── 🐍 gui.py                       # Main GUI application
├── 🐍 deploy.py                    # Contract deployment script
├── 🐍 dashboard.py                 # CLI admin dashboard
├── 🐍 alert.py                     # Notification system
├── 🐍 history_report.py            # Certificate history reports
├── 🐍 ownership_transfer.py        # Admin transfer utilities
├── 🐍 seed.py                      # Database seeding script
├── 🐍 snapshot.py                  # Balance snapshot generator
├── 🐍 terminal.py                  # Terminal utilities
└── 🐍 test_security.py             # Security testing suite
```

## 📋 Prerequisites

- **Python 3.8 or higher**
- **Ganache** (local Ethereum blockchain)
- **Git** (for cloning and version control)
- **Solidity Compiler** (automatically installed by deploy script)

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd "Online Course Certificates"
```

### 2. Set Up Python Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Start Ganache
Launch Ganache and ensure it's running on `http://127.0.0.1:8545`

### 4. Deploy Smart Contracts
```bash
python deploy.py
```
This will:
- Install Solidity compiler
- Compile smart contracts
- Deploy to local Ganache network
- Save contract addresses to `addresses.json`

### 5. Launch the Application
```bash
python start.py
```

## 📖 Usage

### For Administrators
1. **Launch GUI**: Run `python start.py` to open the main interface
2. **Register Users**: Add students to the system
3. **Issue Certificates**: Create certificates for course completions
4. **Manage Certificates**: Update, revoke, or verify existing certificates
5. **View Analytics**: Check dashboard for system statistics

### For Students/Verifiers
- Use the verification interface to check certificate authenticity
- Certificates are verified using certificate ID and blockchain records

### CLI Dashboard
```bash
python dashboard.py
```
Provides command-line access to all administrative functions.

## 📄 Smart Contracts

### CertificateRegistry.sol
**Purpose**: Main contract for certificate lifecycle management

**Key Functions**:
- `issueCertificate()`: Create new certificates
- `verifyCertificate()`: Check certificate validity
- `revokeCertificate()`: Invalidate certificates
- `updateCertificate()`: Modify certificate details
- `registerUser()`: Register students
- `batchIssueCertificates()`: Bulk certificate creation

**Events**:
- `CertificateIssued`
- `CertificateUpdated`
- `CertificateRevoked`
- `OwnershipTransferred`

### CertificateCoin.sol
**Purpose**: ERC-20 compatible token for rewards

**Key Functions**:
- `mint()`: Create new tokens (admin only)
- `transfer()`: Transfer tokens between addresses
- `balanceOf()`: Check token balance

**Token Details**:
- Name: Certificate Coin
- Symbol: CERT
- Decimals: 18

## 🐍 Scripts Overview

| Script | Purpose |
|--------|---------|
| `start.py` | Application launcher with Ganache connection check |
| `gui.py` | Main graphical user interface |
| `deploy.py` | Smart contract compilation and deployment |
| `dashboard.py` | Command-line administrative dashboard |
| `alert.py` | Notification and alert system |
| `history_report.py` | Generate certificate history reports |
| `ownership_transfer.py` | Transfer admin ownership |
| `seed.py` | Populate initial data |
| `snapshot.py` | Generate account balance snapshots |
| `terminal.py` | Terminal utility functions |
| `test_security.py` | Security testing and validation |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 Python style guidelines
- Write comprehensive tests for new features
- Update documentation for API changes
- Ensure smart contract security best practices

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**Built with ❤️ for secure and transparent online education**
