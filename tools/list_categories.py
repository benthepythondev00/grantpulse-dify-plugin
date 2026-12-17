from __future__ import annotations

from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools.grantpulse_client import GrantPulseApiError, call_tool, display_error


class ListCategoriesTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        api_key = str(self.runtime.credentials.get("api_key") or "").strip()
        try:
            data = call_tool("list_categories", {}, api_key)
        except GrantPulseApiError as exc:
            yield self.create_text_message(f"Error: {display_error(exc)}")
            return

        categories = data.get("categories") or []
        filters = data.get("eligibility_filters") or []
        lines = [
            "GrantPulse: {open_count} open federal grants, {closing} closing within 30 days.".format(
                open_count=data.get("open_grants_total", 0),
                closing=data.get("closing_within_30d", 0),
            )
        ]
        for category in categories:
            lines.append(
                "- {name} ({slug}): {count} open".format(
                    name=category.get("category_name", ""),
                    slug=category.get("category_slug", ""),
                    count=category.get("open_grants", 0),
                )
            )
        if filters:
            lines.append(
                "Eligibility filters: "
                + ", ".join(f"{item.get('code', '')}={item.get('label', '')}" for item in filters)
            )
        yield self.create_json_message(data)
        yield self.create_text_message("\n".join(lines))
