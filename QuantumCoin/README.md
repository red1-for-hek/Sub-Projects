# QuantumCoin (QTC) — A Cryptocurrency of the New Era

![Solidity](https://img.shields.io/badge/Solidity-%5E0.8.20-363636?logo=solidity)
![Ethereum](https://img.shields.io/badge/Chain-EVM-3C3C3D?logo=ethereum)
![Status](https://img.shields.io/badge/Status-Learning_Project-orange)

> **A crypto currency of the new era** — an experimental Solidity token built to learn how blockchain currencies work under the hood.

QuantumCoin (`QTC`) is a minimal, ERC-20-style token contract written in **Solidity 0.8.20**. It implements the core mechanics every cryptocurrency is built on: a fixed supply minted at deployment, address balances, and transfers — all on-chain, all verifiable.

This is a **learning project**: the goal is to understand token mechanics from first principles, not to launch a production currency. Nothing here is financial advice, nothing is deployed to mainnet, and the contract is intentionally simple.

---

## What the contract implements

| Feature | Status | Notes |
|---|---|---|
| Token metadata (name, symbol, decimals) | Done | `QuantumCoin` / `QTC` / 18 decimals |
| Supply minted in constructor | Done | `initialSupply * 10**18`, credited to deployer |
| Balance tracking | Done | `balanceOf(address)` mapping |
| Transfers | Done | `transfer(to, value)` with zero-address + balance checks |
| `Transfer` events | Done | Indexed `from` / `to` for explorers |
| `approve` / `allowance` (ERC-20) | Roadmap | Not implemented yet |
| Unit tests | Roadmap | Foundry / Hardhat test suite |
| Testnet deployment | Roadmap | Sepolia / Amoy deployment scripts |

## Contract interface

```solidity
constructor(uint256 initialSupply)     // mints initialSupply QTC to the deployer
function transfer(address to, uint256 value) external returns (bool)
function balanceOf(address) public view returns (uint256)
function totalSupply() public view returns (uint256)
```

## Getting started

Compile and test with [Foundry](https://book.getfoundry.sh/) (recommended):

```bash
git clone https://github.com/red1-for-hek/QuantumCoin.git
cd QuantumCoin
forge build
forge test
```

Or with Hardhat:

```bash
npm init -y && npm install --save-dev hardhat
npx hardhat compile
```

## Repository layout

```
QuantumCoin/
├── contracts/QuantumCoin.sol   # The token contract (Solidity ^0.8.20)
├── deployment/                 # Deployment scripts & notes
├── docs/                       # Design notes
└── marketing/                  # Branding assets
```

## Roadmap

1. ERC-20 completeness: `approve`, `allowance`, `transferFrom`
2. Foundry test suite with fuzzing on `transfer`
3. Testnet deployment + Etherscan verification
4. Optional: mint/burn controls, cap enforcement

## Disclaimer

QuantumCoin is an educational smart-contract experiment by a student developer in Bangladesh. It has no official deployment, no pre-sale, and no investment value. Always read contract code before interacting with any token.

## Connect

Built by [Redoyanul Haque](https://github.com/red1-for-hek) — solo developer from Bangladesh learning in public.

**Suggested topics:** `solidity` `ethereum` `erc20` `smart-contracts` `blockchain` `token` `web3` `learning-project`
