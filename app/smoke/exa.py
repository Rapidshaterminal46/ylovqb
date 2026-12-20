# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""python -m app.smoke.exa  (needs EXA_API_KEY; about $0.02)"""
from ..adapters.exa import VERIFIED, ExaAdapter
from ._runner import main_for

PAYLOADS = {"web.search": {"query": "openrouter for growth data agents", "limit": 5}}
if __name__ == "__main__":
    raise SystemExit(main_for("exa", ExaAdapter, PAYLOADS, lambda s: bool(s.exa_api_key), VERIFIED))
