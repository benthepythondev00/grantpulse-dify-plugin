from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.grantpulse_client import (
    GrantPulseApiError,
    call_tool,
    clean_int,
    display_error,
    format_grant_line,
    normalize_filter,
)


class GetClosingSoonGrantsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        arguments = {
            "days": clean_int(tool_parameters.get("days"), 30, 1, 90),
            "eligibility": normalize_filter(tool_parameters.get("eligibility")),
            "agency": str(tool_parameters.get("agency") or "").strip(),
            "limit": clean_int(tool_parameters.get("limit"), 10, 1, 50),
        }
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("get_closing_soon_grants", arguments, api_key)
        except GrantPulseApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        grants = data.get("grants") or []
        lines = [
            "GrantPulse: {total} open grants close within {days} days; showing {shown} ({tier} tier).".format(
                total=data.get("total_matching", len(grants)),
                days=data.get("window_days", arguments["days"]),
                shown=len(grants),
                tier=data.get("tier", "free_public"),
            )
        ]
        for grant in grants:
            lines.append(format_grant_line(grant))
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
