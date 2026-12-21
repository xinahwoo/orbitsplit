# OrbitSplit — group bills, settled on Stellar

Split a group expense, compute who owes whom with the fewest transfers, and
settle in XLM on Stellar in seconds for a fraction of a cent. No IOU
spreadsheets, no "I'll pay you back later" — every settlement is a verifiable
on-chain payment with a memo naming the bill.

Built for **Stellar Hacks: Full Orbit** (DoraHacks, Dec 2026).

## Who it's for
Roommates, travel groups, hackathon teams — anyone splitting shared costs who
wants settlement to be instant, final, and auditable instead of tracked in a
chat thread.

## How it works
1. `orbitsplit/core.py` — pure, unit-tested split logic: net balances per
   person (Stellar 7-decimal stroop precision, remainder-safe) and a greedy
   minimal-transfer settlement plan.
2. `orbitsplit/stellar_client.py` — Stellar testnet client (Friendbot funding,
   Horizon balance reads, signed native-XLM payments with bill memos).
3. `orbitsplit/demo.py` — end-to-end demo: creates 3 funded testnet accounts,
   splits a dinner + taxi + dessert, settles on-chain, prints tx hashes.

## Run it (judges: one command)
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m orbitsplit.demo
```
Tests: `.venv/bin/pip install pytest && .venv/bin/python -m pytest -q` (5 passed)

No API keys, no secrets, no cost: testnet XLM comes from Friendbot.

## Verified on Stellar testnet (2026-12-20)
- Carol → Alice 34 XLM: https://stellar.expert/explorer/testnet/tx/04765a341a5a87ea4e1e1e2cd3ba3fb5a9beef6c26736dff937cc124deac3569
- Bob → Alice 10 XLM: https://stellar.expert/explorer/testnet/tx/79f309f841a2ed085a406d6aa14875a7329033742fc9da0c742eea1272f1ea8f
- Full run log: `docs/testnet-run.txt`

## Honest scope / roadmap
Demo uses throwaway testnet accounts and native XLM. Next: mainnet + USDC
asset support, SEP-7 payment-request links so each debtor approves in their
own wallet (no custodial keys), and a Soroban escrow for group pots.
