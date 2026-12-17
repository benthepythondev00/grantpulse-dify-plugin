from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.grantpulse_client import (
    GrantPulseApiError,
    call_tool,
    display_error,
    format_usd,
)


class GetGrantDetailsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        identifier = str(tool_parameters.get("identifier") or "").strip()
        if not identifier:
            yield self.create_text_message(
                "Error: identifier is required (Grants.gov opportunity number or GrantPulse grant ID)."
            )
            return

        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("get_grant_details", {"identifier": identifier}, api_key)
        except GrantPulseApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        close_date = str(data.get("close_date") or "")
        days = data.get("days_until_close")
        deadline = f"{close_date} ({days} days left)" if close_date and days is not None else close_date
        tags = ", ".join(str(tag) for tag in data.get("eligibility_tags") or []) or "not listed"
        cfda = ", ".join(str(code) for code in data.get("cfda_numbers") or []) or "not listed"
        ceiling = format_usd(data.get("award_ceiling_usd")) or "not listed"
        floor = format_usd(data.get("award_floor_usd")) or "not listed"
        median = format_usd(data.get("usaspending_agency_median_usd")) or "not available"
        cost_sharing = "required" if data.get("cost_sharing_required") else "not required"
        lines = [
            f"{data.get('title', '')} ({data.get('opp_number', '')})",
            f"Agency: {data.get('agency_name', '')}",
            f"Award ceiling: {ceiling}; floor: {floor}; USAspending agency median: {median}",
            f"Deadline: {deadline or 'not listed'}",
            f"Eligibility: {tags}",
            f"CFDA numbers: {cfda}",
            f"Cost sharing: {cost_sharing}",
            f"Official URL: {data.get('official_url', '')}",
            f"Synopsis: {data.get('synopsis', '')}",
        ]
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
