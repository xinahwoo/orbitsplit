"""One-command demo: python -m orbitsplit.demo
Creates 3 testnet accounts, splits a group dinner, settles on-chain."""
from decimal import Decimal
from .core import Expense, compute_balances, settle
from .stellar_client import new_funded_account, balance_xlm, pay

def main():
    names = ["Alice", "Bob", "Carol"]
    print("Creating + funding testnet accounts via Friendbot...")
    accts = {n: new_funded_account() for n in names}
    for n, kp in accts.items():
        print(f"  {n}: {kp.public_key}  balance={balance_xlm(kp.public_key)} XLM")
    expenses = [
        Expense("Alice", Decimal("90"), names, "dinner"),
        Expense("Bob", Decimal("30"), names, "taxi"),
        Expense("Carol", Decimal("12"), ["Alice", "Carol"], "dessert"),
    ]
    balances = compute_balances(expenses)
    print("\nNet balances (XLM, + = receives):", {k: str(v) for k, v in balances.items()})
    transfers = settle(balances)
    print("Settlement plan:", [(a, b, str(c)) for a, b, c in transfers])
    print("\nSettling on Stellar testnet...")
    hashes = []
    for debtor, creditor, amount in transfers:
        h = pay(accts[debtor], accts[creditor].public_key, amount,
                f"OrbitSplit {debtor}->{creditor}")
        hashes.append(h)
        print(f"  {debtor} -> {creditor} {amount} XLM  tx={h}")
        print(f"    https://stellar.expert/explorer/testnet/tx/{h}")
    print("\nFinal balances:")
    for n, kp in accts.items():
        print(f"  {n}: {balance_xlm(kp.public_key)} XLM")
    return hashes

if __name__ == "__main__":
    main()
