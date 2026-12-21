"""Pure split/settlement logic (no network, fully unit-tested)."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_DOWN

STROOPS = Decimal("0.0000001")  # Stellar smallest unit: 7 decimals

@dataclass
class Expense:
    payer: str
    amount: Decimal
    participants: list
    memo: str = ""

def _q(x: Decimal) -> Decimal:
    return x.quantize(STROOPS, rounding=ROUND_DOWN)

def compute_balances(expenses):
    """Return {person: net Decimal}; positive = should receive."""
    bal = {}
    for e in expenses:
        if e.amount <= 0:
            raise ValueError("amount must be positive")
        if not e.participants:
            raise ValueError("participants required")
        share = _q(e.amount / len(e.participants))
        remainder = e.amount - share * len(e.participants)
        bal[e.payer] = bal.get(e.payer, Decimal(0)) + e.amount
        for i, p in enumerate(e.participants):
            owed = share + (remainder if i == 0 else Decimal(0))
            bal[p] = bal.get(p, Decimal(0)) - owed
    return {k: _q(v) for k, v in bal.items()}

def settle(balances):
    """Greedy minimal transfers [(debtor, creditor, amount), ...]."""
    debtors = sorted(([k, -v] for k, v in balances.items() if v < 0), key=lambda x: -x[1])
    creditors = sorted(([k, v] for k, v in balances.items() if v > 0), key=lambda x: -x[1])
    out, i, j = [], 0, 0
    while i < len(debtors) and j < len(creditors):
        pay = min(debtors[i][1], creditors[j][1])
        if pay > 0:
            out.append((debtors[i][0], creditors[j][0], _q(pay)))
        debtors[i][1] -= pay; creditors[j][1] -= pay
        if debtors[i][1] == 0: i += 1
        if creditors[j][1] == 0: j += 1
    return out
