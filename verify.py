import csv

with open("Demand.csv", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len({r["Date"] for r in rows}) == 144
assert sum(int(r["Passengers"]) for r in rows) == 40363000
print("Verified 144 months and 40,363,000 passengers")
