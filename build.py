"""Build the CSV files in data/ from bancnota.com's per-currency downloads (needs only the Python standard library).

Usage: python3 build.py
"""
import calendar, csv, io, pathlib, re, urllib.request

SITE = "https://bancnota.com"
out = pathlib.Path(__file__).resolve().parent / "data"
out.mkdir(exist_ok=True)

def get(path):
    req = urllib.request.Request(SITE + path, headers={"User-Agent": "Mozilla/5.0 (compatible; bnm-exchange-rates build)"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8")

current = {m.upper() for m in re.findall(r"/en/rates/([a-z]{3})<", get("/sitemap.xml"))}
codes = sorted(current | {"BGN", "HRK"})  # the lev and the kuna were replaced by the euro
rates = {}
for code in codes:
    for row in csv.DictReader(io.StringIO(get(f"/curs/{code.lower()}.csv"))):
        rates.setdefault(row["date"], {})[code] = row["mdl_per_unit"]

dates = sorted(rates)
def write(name, header, rows):
    with open(out / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(header); w.writerows(rows)

write("rates_long.csv", ["date", "currency", "mdl_per_unit"], ([d, c, rates[d][c]] for d in dates for c in codes if c in rates[d]))
write("rates_wide.csv", ["date", *codes], ([d, *(rates[d].get(c, "") for c in codes)] for d in dates))

months = {}
for d in dates:
    for c, v in rates[d].items(): months.setdefault((d[:7], c), []).append(float(v))
write("monthly_averages.csv", ["month", "currency", "average", "minimum", "maximum", "days", "complete"],
      ([m, c, f"{sum(v) / len(v):.6f}", min(v), max(v), len(v), str(len(v) == calendar.monthrange(int(m[:4]), int(m[5:]))[1]).lower()] for (m, c), v in sorted(months.items())))
print(len(dates), "days,", dates[0], "to", dates[-1], "·", len(codes), "currencies")
