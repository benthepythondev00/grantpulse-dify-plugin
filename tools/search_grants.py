from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.grantpulse_client import (
    GrantPulseApiError,
    call_tool,
    clean_choice,
    clean_float,
    clean_int,
    display_error,
    format_grant_line,
    normalize_filter,
)

SORTS = ("close_date", "ceiling_desc", "newest")


class SearchGrantsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        arguments: dict[str, Any] = {
            "q": str(tool_parameters.get("query") or "").strip(),
            "category": str(tool_parameters.get("category") or "").strip(),
            "eligibility": normalize_filter(tool_parameters.get("eligibility")),
            "agency": str(tool_parameters.get("agency") or "").strip(),
            "sort": clean_choice(tool_parameters.get("sort"), SORTS, "close_date"),
            "limit": clean_int(tool_parameters.get("limit"), 10, 1, 50),
        }
        closing_days = clean_int(tool_parameters.get("closing_within_days"), 0, 0, 365)
        min_award = clean_float(tool_parameters.get("min_award"), 0.0, 0.0, 1_000_000_000.0)
        if closing_days > 0:
            arguments["closing_within_days"] = closing_days
        if min_award > 0:
            arguments["min_award"] = min_award

        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("search_grants", arguments, api_key)
        except GrantPulseApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        grants = data.get("grants") or []
        lines = [
            "GrantPulse: {total} open federal grants matched; showing {shown} ({tier} tier).".format(
                total=data.get("total_matching", len(grants)),
                shown=len(grants),
                tier=data.get("tier", "free_public"),
            )
        ]
        for grant in grants:
            lines.append(format_grant_line(grant))
        if data.get("upgrade_note"):
            lines.append(str(data["upgrade_note"]))
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
