# solrent 🧹🟣

**You have free SOL trapped in your wallet — go get it.** Every SPL token account locks ~0.002 SOL as rent. Airdrops, dead tokens, and one-off swaps leave behind dozens of **empty** token accounts, each holding your SOL hostage. `solrent` finds them and tells you exactly how much you can reclaim by closing them. Zero dependencies (RPC over stdlib).

[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org)
[![Solana](https://img.shields.io/badge/chain-Solana-9945FF.svg)](https://solana.com)
[![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](pyproject.toml)

```text
$ solrent 7Np41oeYqPefeNQEHSv1UDhYrehxin3NStELsSKCT4K2

🧹 solrent — 64 token accounts · 41 are empty
   💰 Reclaimable: 0.083612 SOL by closing 41 empty accounts
```

## Usage
```bash
solrent <WALLET_ADDRESS>                       # live, via public RPC
solrent <WALLET> --rpc https://your-rpc        # custom RPC
solrent --file accounts.json --json            # offline (getTokenAccountsByOwner output)
```

## How it works
Fetches your token accounts (`getTokenAccountsByOwner`), keeps the ones with a **zero balance** (safe to close), and sums the rent lamports they hold. Closing them returns that SOL to you. `solrent` only *reports* — you close with your wallet, in control of your keys.

## Install
```bash
pip install solrent
```

## License
MIT
