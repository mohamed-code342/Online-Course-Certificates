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

    function transferOwnership(address newAdmin) public onlyOwner {
        require(newAdmin != address(0), "Error: Invalid new admin address!");
        admin = newAdmin;
    }
}