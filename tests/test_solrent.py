"""Tests for solrent."""
from solrent import analyze
from solrent.core import RENT_PER_TOKEN_ACCOUNT


def test_finds_empty_accounts():
    accounts = [
        {"pubkey": "a", "amount": "0", "mint": "m1", "lamports": RENT_PER_TOKEN_ACCOUNT},
        {"pubkey": "b", "amount": "100", "mint": "m2", "lamports": RENT_PER_TOKEN_ACCOUNT},
        {"pubkey": "c", "amount": "0", "mint": "m3", "lamports": RENT_PER_TOKEN_ACCOUNT},
    ]
    rep = analyze(accounts)
    assert rep.total_accounts == 3
    assert len(rep.closeable) == 2
    assert rep.reclaimable_lamports == 2 * RENT_PER_TOKEN_ACCOUNT


def test_reclaimable_sol():
    rep = analyze([{"pubkey": "a", "amount": "0", "lamports": 2039280}])
    assert rep.reclaimable_sol == round(2039280 / 1e9, 6)


def test_no_empties():
    rep = analyze([{"pubkey": "a", "amount": "5", "lamports": 2039280}])
    assert rep.closeable == [] and rep.reclaimable_sol == 0.0


def test_missing_lamports_defaults():
    rep = analyze([{"pubkey": "a", "amount": "0"}])
    assert rep.reclaimable_lamports == RENT_PER_TOKEN_ACCOUNT
