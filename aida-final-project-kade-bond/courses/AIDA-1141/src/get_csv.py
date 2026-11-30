
import io
import urllib.request
import urllib.error
import zipfile
from pathlib import Path

# Project paths
ROOT = Path(__file__).resolve().parent.parent
VOL_DIR = ROOT / "data" / "raw" / "vol"

BASE_URL = "https://www.petrinex.gov.ab.ca/publicdata/API/Files/AB/Vol"

YEARS = [2024, 2025, 2026]


def extract_csv(data, year, month, depth=0):
    """Extract CSV files, including CSVs inside nested ZIPs."""

    if depth > 5:
        return 0

    archive = io.BytesIO(data)

    if not zipfile.is_zipfile(archive):
        if data.lstrip().startswith(b'"') or b"," in data[:500]:
            filename = f"{year}-{month:02d}-data.csv"
            destination = VOL_DIR / filename

            if not destination.exists():
                destination.write_bytes(data)
                return 1

        raise ValueError("Download was not a valid ZIP or CSV")

    count = 0

    with zipfile.ZipFile(archive) as z:
        for item in z.infolist():
            if item.is_dir():
                continue

            name = Path(item.filename).name
            content = z.read(item.filename)

            if name.lower().endswith(".zip"):
                count += extract_csv(content, year, month, depth + 1)

            elif name.lower().endswith(".csv"):
                filename = f"{year}-{month:02d}-{name}"
                destination = VOL_DIR / filename

                if destination.exists():
                    print(f"  Already exists: {filename}")
                    continue

                destination.write_bytes(content)
                count += 1
                print(f"  Saved: {filename}")

    return count


def download_month(year, month):
    month_str = f"{month:02d}"
    url = f"{BASE_URL}/{year}-{month_str}/CSV"

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=120) as response:
            data = response.read()

        count = extract_csv(data, year, month)

        if count:
            print(f"[OK] {year}-{month_str}: {count} CSV(s)")
        else:
            print(f"[SKIP] {year}-{month_str}: No new files")

    except urllib.error.HTTPError as e:
        print(f"[SKIP] {year}-{month_str}: HTTP {e.code}")

    except Exception as e:
        print(f"[ERROR] {year}-{month_str}: {e}")


def main():
    VOL_DIR.mkdir(parents=True, exist_ok=True)

    print("Petrinex Volumetric Downloader")
    print(f"Destination: {VOL_DIR}\n")

    for year in YEARS:
        print(f"\n========== {year} ==========")

        for month in range(1, 13):
            download_month(year, month)

    print("\nAll downloads finished!")
    print(f"CSV files available: {len(list(VOL_DIR.glob('*.csv')))}")


if __name__ == "__main__":
    main()
