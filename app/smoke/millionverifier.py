# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""python -m app.smoke.millionverifier  (needs MILLIONVERIFIER_API_KEY; 1 credit)"""
from ..adapters.millionverifier import VERIFIED, MillionVerifierAdapter
from ._runner import main_for

PAYLOADS = {"contact.verify": {"email": "hello@routergrowth.com"}}
if __name__ == "__main__":
    raise SystemExit(main_for("millionverifier", MillionVerifierAdapter, PAYLOADS,
                              lambda s: bool(s.millionverifier_api_key), VERIFIED))
