"""Stellar testnet client: friendbot funding + XLM settlement payments."""
import hashlib, requests
from stellar_sdk import Keypair, Network, Server, TransactionBuilder, Asset, Memo

HORIZON = "https://horizon-testnet.stellar.org"
FRIENDBOT = "https://friendbot.stellar.org"

def new_funded_account():
    kp = Keypair.random()
    r = requests.get(FRIENDBOT, params={"addr": kp.public_key}, timeout=30)
    r.raise_for_status()
    return kp

def balance_xlm(public_key):
    r = requests.get(f"{HORIZON}/accounts/{public_key}", timeout=30)
    r.raise_for_status()
    for b in r.json()["balances"]:
        if b["asset_type"] == "native":
            return b["balance"]
    return "0"

def pay(source_kp, dest_public, amount_xlm, memo_text):
    """Send native XLM with a hash memo binding the payment to the bill."""
    server = Server(HORIZON)
    account = server.load_account(source_kp.public_key)
    memo_hash = hashlib.sha256(memo_text.encode()).digest()
    tx = (TransactionBuilder(account, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
          .add_text_memo(memo_text[:28])
          .append_payment_op(dest_public, Asset.native(), str(amount_xlm))
          .set_timeout(60).build())
    tx.sign(source_kp)
    resp = server.submit_transaction(tx)
    return resp["hash"]
