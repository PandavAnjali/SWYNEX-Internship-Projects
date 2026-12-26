import pandas as pd

INPUT = "practice-data-original.csv"
OUTPUT = "inventory.csv"

df = pd.read_csv(INPUT, dtype={"alert_id": str})
owners = {
    "LAB-01": "Endpoint Operations (fictional assumed owner)",
    "LAB-02": "Identity & Access Lab Team (fictional assumed owner)",
    "LAB-03": "Application & Service Lab Team (fictional assumed owner)",
}
rows = []
for asset, group in df.groupby("asset", sort=True):
    rows.append({
        "asset_id": asset,
        "fictional_asset_owner_assumption": owners.get(asset, "Unassigned - owner not supplied"),
        "alert_record_count": len(group),
        "low_count": int((group["severity"].str.lower() == "low").sum()),
        "medium_count": int((group["severity"].str.lower() == "medium").sum()),
        "high_count": int((group["severity"].str.lower() == "high").sum()),
        "event_types": "; ".join(sorted(group["event"].dropna().unique())),
        "data_sources": "; ".join(sorted(group["source"].dropna().unique())),
        "first_seen_utc": group["timestamp"].min(),
        "last_seen_utc": group["timestamp"].max(),
        "scope": "Fictional practice lab only",
    })
pd.DataFrame(rows).to_csv(OUTPUT, index=False)
print(f"Created {OUTPUT} with {len(rows)} fictional lab assets.")
