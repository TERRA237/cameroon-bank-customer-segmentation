"""Generate simulated retail banking customers and transactions for a Cameroonian bank.

Synthetic data only. Customer types, channels and amounts follow typical
patterns for Cameroonian retail banking; no real bank's records are used.
"""
import pathlib
import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
OUT = pathlib.Path(__file__).resolve().parents[1] / "data"
OUT.mkdir(exist_ok=True)

# hidden personas drive behaviour; they are NOT saved, the model must rediscover them
personas = {
    #               share, tx/month, avg amount XAF, recency days, mobile share
    "salaried":     (0.35, 9, 45_000, 6, 0.55),
    "trader":       (0.25, 22, 120_000, 3, 0.75),
    "sme":          (0.10, 30, 650_000, 2, 0.45),
    "diaspora_rx":  (0.10, 3, 180_000, 20, 0.35),
    "dormant":      (0.20, 0.6, 25_000, 120, 0.2),
}
cities = ["Douala", "Yaounde", "Bafoussam", "Bamenda", "Garoua", "Buea", "Limbe", "Kribi"]
city_p = [0.33, 0.3, 0.08, 0.07, 0.07, 0.06, 0.05, 0.04]

n = 2000
names = list(personas)
pers = rng.choice(names, n, p=[personas[k][0] for k in names])
customers = pd.DataFrame({
    "customer_id": [f"C{50000 + i}" for i in range(n)],
    "city": rng.choice(cities, n, p=city_p),
    "age": rng.integers(19, 70, n),
    "gender": rng.choice(["F", "M"], n),
    "account_open_date": (pd.Timestamp("2015-01-01") + pd.to_timedelta(rng.integers(0, 3400, n), unit="D")).date,
    "has_loan": (rng.random(n) < np.where(pers == "sme", 0.6, np.where(pers == "salaried", 0.35, 0.1))).astype(int),
})

end = pd.Timestamp("2026-11-30")
rows = []
channels = ["Mobile app", "Mobile money transfer", "Branch", "ATM", "Card POS"]
for cid, p in zip(customers.customer_id, pers):
    _, freq, amt, rec, mob = personas[p]
    k = rng.poisson(freq * 6)
    if k == 0:
        continue
    last = end - pd.Timedelta(days=int(rng.exponential(rec)))
    days = np.sort(rng.integers(0, 182, k))
    dates = last - pd.to_timedelta(182 - days - 1, unit="D")
    dates = dates.where(dates <= last, last)
    amounts = np.round(rng.lognormal(np.log(amt), 0.6, k), -2)
    ch_p = np.array([mob * 0.5, mob * 0.5, (1 - mob) * 0.4, (1 - mob) * 0.4, (1 - mob) * 0.2])
    for d, a, ch in zip(dates, amounts, rng.choice(channels, k, p=ch_p / ch_p.sum())):
        rows.append((cid, d.date(), a, ch, rng.choice(["debit", "credit"], p=[0.55, 0.45])))

tx = pd.DataFrame(rows, columns=["customer_id", "tx_date", "amount_xaf", "channel", "direction"])
tx.insert(0, "tx_id", range(1, len(tx) + 1))
customers.to_csv(OUT / "customers.csv", index=False)
tx.to_csv(OUT / "transactions.csv", index=False)
assert tx.amount_xaf.gt(0).all() and tx.customer_id.isin(customers.customer_id).all()
print(f"customers {len(customers)}, transactions {len(tx)}")
