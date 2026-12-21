from decimal import Decimal
from orbitsplit.core import Expense, compute_balances, settle

def test_equal_split():
    b = compute_balances([Expense("A", Decimal("90"), ["A","B","C"])])
    assert b == {"A": Decimal("60"), "B": Decimal("-30"), "C": Decimal("-30")}

def test_settle_minimal():
    t = settle({"A": Decimal("60"), "B": Decimal("-30"), "C": Decimal("-30")})
    assert sorted(t) == [("B","A",Decimal("30")), ("C","A",Decimal("30"))]

def test_remainder_stroops():
    b = compute_balances([Expense("A", Decimal("10"), ["A","B","C"])])
    assert sum(b.values()) == 0

def test_demo_scenario():
    names=["Alice","Bob","Carol"]
    b = compute_balances([Expense("Alice",Decimal("90"),names),
                          Expense("Bob",Decimal("30"),names),
                          Expense("Carol",Decimal("12"),["Alice","Carol"])])
    assert sum(b.values()) == 0
    t = settle(b)
    # applying transfers zeroes everyone
    bal=dict(b)
    for d,c,a in t: bal[d]+=a; bal[c]-=a
    assert all(v==0 for v in bal.values())

def test_invalid():
    import pytest
    with pytest.raises(ValueError):
        compute_balances([Expense("A", Decimal("0"), ["A"])])
