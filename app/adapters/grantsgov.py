# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Grants.gov: the federal grant opportunity board, exposed as raw endpoints only."""

ENDPOINTS: dict[str, list[str]] = {}
PRICING: dict[str, dict] = {}
VERIFIED: set[str] = set()


class GrantsGovAdapter:
    """Placeholder: no routed capability is served by Grants.gov yet."""

    provider_slug = "grantsgov"

    def __init__(self, price_micro: int):
        self.price_micro = price_micro

    def supported_capabilities(self) -> list[str]:
        return []
