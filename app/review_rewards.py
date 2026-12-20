# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Review rewards are a hosted program; this server offers none."""


from .errors import err


def overview(db, organization_id: str) -> dict:
    return {"platforms": [], "claims": []}


def submit(db, organization_id, user_id, platform, review_url):
    raise err("not_found", "This server offers no review rewards.")


def notify_operators(notice) -> None:
    return None
