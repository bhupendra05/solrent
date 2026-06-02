"""Find closeable (empty) SPL token accounts and the SOL they're locking."""
from __future__ import annotations

import json
import urllib.request
from dataclasses import asdict, dataclass, field
from typing import List

# Rent-exempt minimum for a 165-byte SPL token account (lamports).
RENT_PER_TOKEN_ACCOUNT = 2039280
MAINNET = "https://api.mainnet-beta.solana.com"


@dataclass
class Closeable:
    pubkey: str
    mint: str
    lamports: int


@dataclass
class Report:
    total_accounts: int = 0
    closeable: List[Closeable] = field(default_factory=list)

    @property
    def reclaimable_lamports(self) -> int:
        return sum(c.lamports for c in self.closeable)

    @property
    def reclaimable_sol(self) -> float:
        return round(self.reclaimable_lamports / 1e9, 6)

    def to_dict(self) -> dict:
        return {"total_accounts": self.total_accounts,
                "closeable_count": len(self.closeable),
                "reclaimable_sol": self.reclaimable_sol,
                "closeable": [asdict(c) for c in self.closeable]}


def analyze(accounts: List[dict]) -> Report:
    """accounts: list of {pubkey, amount, mint, lamports}. Empty ones are closeable."""
    rep = Report(total_accounts=len(accounts))
    for a in accounts:
        amount = int(a.get("amount") or 0)
        if amount == 0:
            rep.closeable.append(Closeable(a.get("pubkey", ""), a.get("mint", ""),
                                           int(a.get("lamports", RENT_PER_TOKEN_ACCOUNT))))
    return rep


def _rpc(url: str, method: str, params: list):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read()).get("result")


_TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"


def fetch_token_accounts(owner: str, url: str = MAINNET) -> List[dict]:
    """Fetch parsed token accounts for an owner via getTokenAccountsByOwner."""
    res = _rpc(url, "getTokenAccountsByOwner",
               [owner, {"programId": _TOKEN_PROGRAM}, {"encoding": "jsonParsed"}])
    out = []
    for item in (res or {}).get("value", []):
        info = item["account"]["data"]["parsed"]["info"]
        out.append({"pubkey": item["pubkey"],
                    "amount": info["tokenAmount"]["amount"],
                    "mint": info["mint"],
                    "lamports": item["account"]["lamports"]})
    return out
