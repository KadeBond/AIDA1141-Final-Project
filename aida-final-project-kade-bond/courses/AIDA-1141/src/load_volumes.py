from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
VOL_DIR = ROOT / "data" / "raw" / "vol"
PROCESSED = ROOT / "data" / "processed"
EVIDENCE = ROOT / "evidence"

# only looking at single-well oil batteries
SUBTYPE = "CRUDE OIL SINGLE-WELL BATTERY"
ACTIVITY = "PROD"
PRODUCT = "OIL"

USECOLS = [
    "ProductionMonth", "ReportingFacilityID", "ReportingFacilitySubTypeDesc",
    "FacilityTownship", "FacilityRange", "FacilityMeridian",
    "SubmissionDate", "ActivityID", "ProductID", "Volume", "Hours",
]


def load_oil_history(vol_dir: Path = VOL_DIR) -> pd.DataFrame:
    """Read every monthly file in vol_dir and return one row per battery per month (oil production only)."""
    paths = sorted(p for p in vol_dir.glob("*") if p.suffix.lower() == ".csv")
    if not paths:
        raise FileNotFoundError(f"No CSV files found in {vol_dir}")
    print(f"files found: {len(paths)}")

    frames = []
    for path in paths:
        df = pd.read_csv(path, usecols=USECOLS, low_memory=False)
        # keep oil production rows for single-well batteries, drop everything else
        keep = (
            (df["ReportingFacilitySubTypeDesc"] == SUBTYPE)
            & (df["ActivityID"] == ACTIVITY)
            & (df["ProductID"] == PRODUCT)
        )
        frames.append(df[keep])
    hist = pd.concat(frames, ignore_index=True)
    hist = hist.drop(columns=['ReportingFacilitySubTypeDesc', 'ActivityID', 'ProductID'])

    # these can load as text, so force numbers (bad values become NaN)
    for col in ["Volume", "Hours"]:
        hist[col] = pd.to_numeric(hist[col], errors="coerce")

    hist["month"] = pd.to_datetime(hist["ProductionMonth"].astype(str),
                                   format="%Y-%m", errors="coerce")
    bad = hist["month"].isna().sum()
    if bad:
        print(f"WARNING: {bad} rows have an unparsed ProductionMonth")

    # if a battery has two rows for the same month, keep the latest submission
    hist = (hist.sort_values("SubmissionDate")
                .drop_duplicates(["ReportingFacilityID", "month"], keep="last")
                .sort_values(["ReportingFacilityID", "month"])
                .reset_index(drop=True))

    hist = hist.dropna(subset=['Hours'])

    # volume depends on how long it ran, so also get a rate per hour (skip 0 hours)
    hours = hist["Hours"].where(hist["Hours"] > 0)
    hist["rate_per_hour"] = hist["Volume"] / hours
    return hist


def coverage_summary(hist: pd.DataFrame) -> str:
    # how many months are in the data vs how many there should be with no gaps
    months = sorted(hist["month"].dropna().unique())
    first, last = pd.Timestamp(months[0]), pd.Timestamp(months[-1])
    expected = (last.year - first.year) * 12 + last.month - first.month + 1

    # how many months each battery shows up in
    per_battery = hist.groupby("ReportingFacilityID")["month"].nunique()
    full = int((per_battery == len(months)).sum())
    ge24 = int((per_battery >= 24).sum())

    # top 10 areas by battery count, to see where they cluster
    area = (hist.groupby(["FacilityTownship", "FacilityRange", "FacilityMeridian"])
                ["ReportingFacilityID"].nunique()
                .sort_values(ascending=False).head(10))

    lines = [
        "# Coverage summary",
        "",
        f"Generated {pd.Timestamp.today():%Y-%m-%d}.",
        "",
        f"- Months loaded: {len(months)} ({first:%Y-%m} to {last:%Y-%m})",
        f"- Months expected in that range: {expected}"
        + ("" if expected == len(months) else "  <-- some months are missing"),
        f"- Single-well oil batteries seen: {per_battery.size}",
        f"- Batteries with every loaded month: {full}",
        f"- Batteries with at least 24 months: {ge24}",
        "",
        "Months of data per battery:",
        "",
        "```",
        per_battery.describe().round(1).to_string(),
        "```",
        "",
        "Top areas by number of batteries (township, range, meridian):",
        "",
        "```",
        area.to_string(),
        "```",
        "",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    # load everything, print the summary, then save the outputs
    hist = load_oil_history()
    summary = coverage_summary(hist)
    print(summary)

    EVIDENCE.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    (EVIDENCE / "coverage-summary.md").write_text(summary, encoding="utf-8")
    hist.to_csv(PROCESSED / "oil_single_well_history.csv", index=False)