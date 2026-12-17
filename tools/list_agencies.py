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
    format_usd,
)


class ListAgenciesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        arguments = {"limit": clean_int(tool_parameters.get("limit"), 20, 1, 50)}
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("list_agencies", arguments, api_key)
        except GrantPulseApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        agencies = data.get("agencies") or []
        lines = [
            "GrantPulse: {total} active federal agencies; showing {shown}.".format(
                total=data.get("total_active_agencies", len(agencies)),
                shown=len(agencies),
            )
        ]
        for agency in agencies:
            median = format_usd(agency.get("usaspending_historical_median_usd")) or "not available"
            lines.append(
                "- {name} ({slug}) | open grants: {count} | USAspending median: {median} | {url}".format(
                    name=agency.get("agency_name", ""),
                    slug=agency.get("agency_slug", ""),
                    count=agency.get("open_grants", 0),
                    median=median,
                    url=agency.get("directory_url", ""),
                )
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
