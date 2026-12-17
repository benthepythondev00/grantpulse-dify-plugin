"""Minimal JSON-RPC client for the GrantPulse remote MCP endpoint (stdlib only)."""

from __future__ import annotations

import json
from typing import Any
from urllib import error, request

MCP_ENDPOINT = "https://grants.listingrail.com/mcp"
REQUEST_TIMEOUT_SECONDS = 30
PLUGIN_VERSION = "0.1.0"


class GrantPulseApiError(RuntimeError):
    """Raised when GrantPulse returns an error or an unusable response."""


def _decode_body(raw: bytes, content_type: str) -> dict[str, Any]:
    text = raw.decode("utf-8", errors="replace").strip()
    if "text/event-stream" in content_type or text.startswith("data:"):
        chunks = [line[5:].strip() for line in text.splitlines() if line.startswith("data:")]
        text = chunks[-1] if chunks else ""
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise GrantPulseApiError("GrantPulse returned a non-JSON response.") from exc
    if not isinstance(payload, dict):
        raise GrantPulseApiError("GrantPulse returned an unexpected response shape.")
    return payload


def _extract_result(payload: dict[str, Any]) -> dict[str, Any]:
    rpc_error = payload.get("error")
    if rpc_error:
        message = rpc_error.get("message") if isinstance(rpc_error, dict) else str(rpc_error)
        raise GrantPulseApiError(f"GrantPulse error: {message}")

    result = payload.get("result")
    if not isinstance(result, dict):
        raise GrantPulseApiError("GrantPulse response is missing a result object.")

    structured = result.get("structuredContent")
    if isinstance(structured, dict):
        data = structured
    else:
        content = result.get("content") or []
        text = ""
        if isinstance(content, list) and content and isinstance(content[0], dict):
            text = str(content[0].get("text") or "")
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise GrantPulseApiError("GrantPulse tool result was not valid JSON.") from exc
        if not isinstance(data, dict):
            raise GrantPulseApiError("GrantPulse tool result was not an object.")

    if result.get("isError") or data.get("error"):
        message = data.get("error") or "The GrantPulse API reported an error."
        raise GrantPulseApiError(f"GrantPulse error: {message}")
    return data


def call_tool(
    tool_name: str,
    arguments: dict[str, Any] | None = None,
    api_key: str = "",
) -> dict[str, Any]:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": dict(arguments or {})},
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": f"grantpulse-dify-plugin/{PLUGIN_VERSION}",
    }
    key = str(api_key or "").strip()
    if key:
        headers["X-API-Key"] = key

    req = request.Request(
        MCP_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with request.urlopen(req, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            raw = response.read()
            content_type = response.headers.get("Content-Type", "")
    except error.HTTPError as exc:
        raise GrantPulseApiError(
            f"GrantPulse HTTP {exc.code}. Check your API key or try again later."
        ) from exc
    except error.URLError as exc:
        raise GrantPulseApiError(
            f"Could not reach GrantPulse: {getattr(exc, 'reason', 'network error')}"
        ) from exc
    except TimeoutError as exc:
        raise GrantPulseApiError("GrantPulse timed out after 30 seconds.") from exc

    return _extract_result(_decode_body(raw, content_type))


def clean_int(value: Any, default: int, minimum: int, maximum: int) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(minimum, min(maximum, parsed))


def clean_float(value: Any, default: float, minimum: float, maximum: float) -> float:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        parsed = default
    if parsed != parsed:
        parsed = default
    return max(minimum, min(maximum, parsed))


def clean_choice(value: Any, allowed: tuple[str, ...], default: str) -> str:
    text = str(value or "").strip()
    return text if text in allowed else default


def normalize_filter(value: Any) -> str:
    text = str(value or "").strip()
    return "" if text.lower() in ("", "all", "any") else text


def format_usd(value: Any) -> str:
    try:
        amount = float(value)
    except (TypeError, ValueError):
        return ""
    if amount != amount:
        return ""
    return f"${amount:,.0f}"


def format_grant_line(grant: dict[str, Any]) -> str:
    parts = [
        str(grant.get("opp_number") or ""),
        str(grant.get("title") or ""),
        str(grant.get("agency_name") or ""),
    ]
    close_date = str(grant.get("close_date") or "")
    if close_date:
        days = grant.get("days_until_close")
        suffix = f" ({days} days left)" if isinstance(days, (int, float)) and not isinstance(days, bool) else ""
        parts.append(f"closes {close_date}{suffix}")
    ceiling = format_usd(grant.get("award_ceiling_usd"))
    if ceiling:
        parts.append(f"ceiling {ceiling}")
    median = format_usd(grant.get("usaspending_agency_median_usd"))
    if median:
        parts.append(f"agency median {median}")
    tags = grant.get("eligibility_tags") or []
    if tags:
        parts.append("eligibility " + ", ".join(str(tag) for tag in tags))
    official_url = str(grant.get("official_url") or "")
    if official_url:
        parts.append(official_url)
    return "- " + " | ".join(part for part in parts if part)


def display_error(exc: Exception) -> str:
    return str(exc) if isinstance(exc, GrantPulseApiError) else "GrantPulse request failed."
