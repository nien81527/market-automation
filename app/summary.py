def generate_summary(data):
    if not data:
        return "今天沒有可用的市場資料"

    sorted_by_change = sorted(data, key=lambda x: x["change_pct"], reverse=True)

    top_gainers = sorted_by_change[:2]
    top_losers = sorted(data, key=lambda x: x["change_pct"])[:2]
    watch_list = [item for item in data if item["status"] == "WATCH"]

    lines = []
    lines.append("=== Daily Market Summary ===")
    lines.append("")

    lines.append("Top Gainers:")
    for item in top_gainers:
        sign = "+" if item["change"] >= 0 else ""
        lines.append(
            f'- {item["symbol"]}: {item["close"]} ({sign}{item["change"]}, {sign}{item["change_pct"]}%)'
        )

    lines.append("")
    lines.append("Top Losers:")
    for item in top_losers:
        sign = "+" if item["change"] >= 0 else ""
        lines.append(
            f'- {item["symbol"]}: {item["close"]} ({sign}{item["change"]}, {sign}{item["change_pct"]}%)'
        )

    lines.append("")
    lines.append("Watch List:")
    if watch_list:
        for item in watch_list:
            sign = "+" if item["change"] >= 0 else ""
            lines.append(
                f'- {item["symbol"]}: {item["close"]} ({sign}{item["change"]}, {sign}{item["change_pct"]}%)'
            )
    else:
        lines.append("- None")

    lines.append("")
    lines.append("All Symbols:")
    for item in data:
        sign = "+" if item["change"] >= 0 else ""
        lines.append(
            f'- {item["symbol"]}: Close={item["close"]}, Change={sign}{item["change_pct"]}%, Status={item["status"]}'
        )

    return "\n".join(lines)