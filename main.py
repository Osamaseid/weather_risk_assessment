from datetime import datetime
from properties import properties
from utils import fetch_weather, assess_weather

STATUS_LABEL = {
    "CLEAR":   "✅ CLEAR   — Good to shoot",
    "CAUTION": "⚠️  CAUTION — Monitor conditions",
    "CANCEL":  "❌ CANCEL  — Reschedule shoot",
    "ERROR":   "🔴 ERROR   — Check API or coordinates",
}


def build_report(results: list) -> str:
    lines = [
        "=" * 58,
        "  HighFrame Media — Weather Risk Assessment",
        f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "=" * 58,
    ]
    for r in results:
        lines.append(f"\n  Property : {r['name']}")
        lines.append(f"  Address  : {r['address']}")
        if r["details"]:
            d = r["details"]
            lines.append(f"  Rain Prob: {d['pop']:.0f}%  |  Wind: {d['wind']:.1f} mph  |  Clouds: {d['clouds']}%")
        lines.append(f"  Status   : {STATUS_LABEL[r['status']]}")
        lines.append("  " + "-" * 54)
    lines.append("")
    return "\n".join(lines)


def main():
    results = []
    for prop in properties:
        data = fetch_weather(prop["lat"], prop["lon"])
        status, details = assess_weather(data)
        results.append({
            "name":    prop["name"],
            "address": prop["address"],
            "status":  status,
            "details": details,
        })

    report = build_report(results)
    print(report)

    output_path = "weather_report.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)
        f.write(f"  Report saved to {output_path}\n")


if __name__ == "__main__":
    main()
