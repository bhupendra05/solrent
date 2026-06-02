"""Command-line entrypoint: `solrent`."""
from __future__ import annotations

import argparse
import json
import sys
from typing import Optional, Sequence

from .core import MAINNET, analyze, fetch_token_accounts


def main(argv: Optional[Sequence[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="solrent",
                                description="Reclaim SOL from empty SPL token accounts.")
    p.add_argument("wallet", nargs="?", help="wallet address (live lookup)")
    p.add_argument("--file", help="offline: JSON list of {pubkey,amount,mint,lamports}")
    p.add_argument("--rpc", default=MAINNET)
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)

    try:
        if args.file:
            with open(args.file, encoding="utf-8") as f:
                accounts = json.load(f)
        elif args.wallet:
            accounts = fetch_token_accounts(args.wallet, args.rpc)
        else:
            p.error("provide a wallet address or --file")
    except Exception as e:  # network/parse errors
        print(f"Error: {e}", file=sys.stderr)
        return 3

    rep = analyze(accounts)
    if args.json:
        print(json.dumps(rep.to_dict(), indent=2))
    else:
        print(f"\n🧹 solrent — {rep.total_accounts} token accounts · "
              f"{len(rep.closeable)} are empty")
        print(f"   💰 Reclaimable: {rep.reclaimable_sol} SOL by closing "
              f"{len(rep.closeable)} empty accounts\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
