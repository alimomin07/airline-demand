from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

out = Path("charts")
out.mkdir(exist_ok=True)
base = "https://raw.githubusercontent.com/"
path = "vincentarelbundock/Rdatasets/master/csv/"
raw = pd.read_csv("raw.csv" if Path("raw.csv").exists() else base + path + "datasets/AirPassengers.csv")
if not Path("raw.csv").exists():
    raw.to_csv("raw.csv", index=False)
print(raw.head(), "\nMissing values and duplicates")
print(raw.dtypes, raw.isna().sum(), raw.duplicated().sum())
assert raw.notna().all().all() and raw.value.gt(0).all()
offset = ((raw.time - 1949) * 12).round().astype(int)
assert sorted(offset) == list(range(144))
date = pd.to_datetime(dict(year=1949 + offset // 12,
                           month=1 + offset % 12, day=1))
df = pd.DataFrame({"Date": date, "Passengers": raw.value * 1000})
df = df.sort_values("Date").reset_index(drop=True)
df["Year"] = df.Date.dt.year
df["MonthNo"] = df.Date.dt.month
df["Month"] = df.Date.dt.strftime("%b")
p = df.Passengers
df["PriorYear"] = p.shift(12)
df["ChangePct"] = 100 * p.pct_change(12)
df['MonthLabel'] = df.Date.dt.strftime('%m %b')
df['Quarter'] = 'Q' + df.Date.dt.quarter.astype(str)
df['Period'] = df.Date.dt.strftime('%Y-%m')
df.to_csv("Demand.csv", index=False)
q1, q3 = p.quantile([0.25, 0.75])
fence = 1.5 * (q3 - q1)
print(p.describe(), p.sum(), p.corr(pd.Series(range(len(p)))))
print(p.autocorr(12), df[~p.between(q1-fence, q3+fence)])
wide = df.pivot(index="MonthNo", columns="Year", values="Passengers")
annual = wide.sum()
gap = wide.max() - wide.min()
growth = annual.pct_change().dropna() * 100
print((annual.iloc[-1] / annual.iloc[0]) ** (1/11) - 1)
pd.DataFrame(dict(total=annual, gap=gap, growth=growth)).to_csv(
    "annual.csv")
plots = [
    (annual, "line", "Annual passengers", "Passengers"),
    (growth, "bar", "Annual growth", "Growth (%)"),
    (wide.mean(axis=1), "bar", "Monthly average", "Passengers"),
    (gap, "area", "Annual peak minus minimum", "Passengers"),
    (wide[[1949, 1960]], "line", "First and last year", "Passengers")]
for i, (data, kind, title, unit) in enumerate(plots, 1):
    ax = data.plot(kind=kind, title=title, rot=0, figsize=(9, 4), color=["#007977", "#ce5525"] if i==5 else "#007977")
    ax.set_ylabel(unit)
    ax.set_xlabel("Month number" if i in (3, 5) else "Year")
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.22)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.savefig(out / f"chart{i}.png", dpi=180)
    plt.close()
