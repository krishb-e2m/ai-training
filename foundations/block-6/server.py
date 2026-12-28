from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from mcp.server import MCPServer

mcp = MCPServer("datetime-server")


@mcp.tool()
def check_date_time(timezone: str = "Asia/Kolkata") -> dict:
    """Get the current date, time and weekday in an IANA timezone, e.g. Asia/Kolkata or Europe/London."""
    try:
        now = datetime.now(ZoneInfo(timezone))
    except (ZoneInfoNotFoundError, ValueError):
        raise ValueError(f"Unknown timezone: {timezone}")

    return {
        "timezone": timezone,
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "day": now.strftime("%A"),
        "utc_offset": now.strftime("%z"),
    }


if __name__ == "__main__":
    mcp.run()  # stdio transport by default