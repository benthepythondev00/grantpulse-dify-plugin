from __future__ import annotations

from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.grantpulse_client import GrantPulseApiError, call_tool


class GrantPulseProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = str(credentials.get("api_key") or "").strip()
        try:
            probe = call_tool("search_grants", {"limit": 1}, api_key)
        except GrantPulseApiError as exc:
            raise ToolProviderCredentialValidationError(
                f"Could not validate GrantPulse access: {exc}"
            ) from None
        if api_key and probe.get("tier") != "subscriber":
            raise ToolProviderCredentialValidationError(
                "That API key is not an active GrantPulse subscription. Paste an active Solo or Team key from https://grants.listingrail.com/portal, or leave the field blank for the free public tier."
            )
