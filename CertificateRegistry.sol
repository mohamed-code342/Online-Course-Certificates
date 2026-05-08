// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract CertificateRegistry {

    // ── Access Control ──
    address public admin;

    constructor() {
        admin = msg.sender;
    }

    modifier onlyOwner() {
        require(msg.sender == admin, "Error: Admin only!");
        _;
    }

    function getAdmin() public view returns (address) {
        return admin;
    }

    // ── Pause / Resume ──
    bool public paused = false;

    modifier whenNotPaused() {
        require(!paused, "Error: Contract is paused!");
        _;
    }

    function pause() public onlyOwner {
        paused = true;
    }

    function resume() public onlyOwner {
        paused = false;
    }

    // ── User Registration ──
    mapping(address => string) public userNames;
    mapping(address => bool)   private registered;

    function registerUser(string memory name) public {
        require(!registered[msg.sender], "Error: Already registered!");
        require(bytes(name).length > 0,  "Error: Name cannot be empty!");
        userNames[msg.sender] = name;
        registered[msg.sender] = true;
    }

    function isRegistered(address user) public view returns (bool) {
        return registered[user];
    }

    // ── Certificate Struct & Storage ──
    struct Certificate {
        uint256 id;
        string  studentName;
        string  courseName;
        address studentAddress;
        uint256 issueDate;
        bool    isValid;
    }

    mapping(uint256 => Certificate) public certificates;
    uint256 public totalCertificates;

    event CertificateIssued(uint256 indexed certId, address indexed student, string courseName, uint256 issueDate);
    event CertificateUpdated(uint256 indexed certId);
    event CertificateRevoked(uint256 indexed certId);

    // ── Issue Certificate ──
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

        emit CertificateIssued(newId, studentAddress, courseName, block.timestamp);
        return newId;
    }

    // ── Update Certificate ──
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

    // ── Revoke Certificate ──
    function revokeCertificate(uint256 certId) public onlyOwner {
        require(certId > 0 && certId <= totalCertificates, "Error: Certificate not found!");
        certificates[certId].isValid = false;
        emit CertificateRevoked(certId);
    }

    // ── Batch Issue ──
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

            emit CertificateIssued(newId, studentAddresses[i], courseNames[i], block.timestamp);
        }
    }

    // ── Transfer Ownership ──
    event OwnershipTransferred(address indexed oldAdmin, address indexed newAdmin);

    function transferOwnership(address newAdmin) public onlyOwner {
        require(newAdmin != address(0), "Error: Invalid new admin address!");
        emit OwnershipTransferred(admin, newAdmin);
        admin = newAdmin;
    }

    // ── Verify Certificate ──
    function verifyCertificate(uint256 certId)
        public view
        returns (string memory, string memory, address, uint256, bool)
    {
        require(certId > 0 && certId <= totalCertificates, "Error: Certificate not found!");
        Certificate memory c = certificates[certId];
        return (c.studentName, c.courseName, c.studentAddress, c.issueDate, c.isValid);
    }

    // ── Count by Course ──
    function countCertificatesByCourse(string memory courseName)
        public view returns (uint256 count)
    {
        for (uint256 i = 1; i <= totalCertificates; i++) {
            if (keccak256(bytes(certificates[i].courseName)) == keccak256(bytes(courseName))) {
                count++;
            }
        }
    }
}