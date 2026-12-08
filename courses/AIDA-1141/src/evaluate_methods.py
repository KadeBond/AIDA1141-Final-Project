"""
Backtest forecasting methods against actual future performance using time-based
windows (no test month is ever used to build a forecast).

Run after load_volumes.py from courses/AIDA-1141/:
    python src\\evaluate_methods.py
    python src\\evaluate_methods.py --missing-as-zero
"""
import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd

from dca_exp import dca_exp

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "evidence"
WEIGHTS = ROOT / "data" / "processed" / "lstm.pt"

RECENT = 3
TREND_MONTHS = 6
MIN_HISTORY = 12
FLAG_SHARE = 0.20
THRESHOLDS = [0.2, 0.3, 0.4]
SIZES = ["small", "medium", "large"]
ROLES = {
    "random": "baseline", "last_month": "baseline", "mean_last3": "baseline",
    "trend6": "baseline", "dca_exp": "candidate", "lstm": "candidate",
}
ORDER = list(ROLES)
NO_FLAG = {"mean_last3"}


def build_wide(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["month"] = pd.to_datetime(df["ProductionMonth"].astype(str), format="%Y-%m")
    wide = df.pivot_table(index="ReportingFacilityID", columns="month",
                          values="rate_per_hour", aggfunc="last")
    return wide.reindex(columns=pd.date_range(wide.columns.min(), wide.columns.max(), freq="MS"))


def last_month(X, h):
    return X[:, -1]


def mean_last3(X, h):
    return X[:, -RECENT:].mean(axis=1)


def trend6(X, h):
    y = X[:, -TREND_MONTHS:]
    t = np.arange(TREND_MONTHS)
    future_t = np.arange(TREND_MONTHS, TREND_MONTHS + h)
    out = np.array([np.mean(np.polyval(np.polyfit(t, row, 1), future_t)) for row in y])
    return np.clip(out, 0, None)


FORECASTS = {"last_month": last_month, "mean_last3": mean_last3,
             "trend6": trend6, "dca_exp": dca_exp}


def add_rates(df: pd.DataFrame, hit_col: str, flag_col: str, total_col: str) -> pd.DataFrame:
    out = df.copy()
    prec = out[hit_col] / out[flag_col]
    base = out["all_hits"] / out[total_col]
    out["precision"] = prec.round(3)
    out["base_rate"] = base.round(3)
    out["lift"] = (prec / base).round(2)
    return out


def ordered_methods(df: pd.DataFrame) -> pd.DataFrame:
    idx = df.index.get_level_values("method") if df.index.nlevels > 1 else df.index
    present = [m for m in ORDER if m in idx]
    return df.reindex(present, level="method") if df.index.nlevels > 1 else df.reindex(present)


def evaluate(wide, test_start, h, missing_as_zero, seed=0):
    months = wide.columns
    vals = wide.to_numpy(dtype=float)
    rng = np.random.default_rng(seed)

    cutoffs = [t for t in range(len(months) - h) if months[t + 1] >= test_start][::h]
    if not cutoffs:
        raise SystemExit("No test windows: check --test-start against the months loaded.")

    err_rows, flag_rows, size_rows, notes = [], [], [], []
    for t in cutoffs:
        X = vals[:, : t + 1]
        fut = vals[:, t + 1: t + 1 + h]

        ok = (~np.isnan(X[:, -TREND_MONTHS:]).any(axis=1)
              & ((~np.isnan(X)).sum(axis=1) >= MIN_HISTORY))
        X, fut = X[ok], fut[ok]

        vanished = int(np.isnan(fut).any(axis=1).sum())
        if missing_as_zero:
            fut = np.nan_to_num(fut, nan=0.0)
        else:
            keep = ~np.isnan(fut).any(axis=1)
            X, fut = X[keep], fut[keep]

        recent = X[:, -RECENT:].mean(axis=1)
        pos = recent > 0
        X, fut, recent = X[pos], fut[pos], recent[pos]

        n = len(X)
        actual_level = fut.mean(axis=1)
        actual_drop = 1 - actual_level / recent
        k = max(1, math.ceil(FLAG_SHARE * n))
        label = months[t].strftime("%Y-%m")
        notes.append(f"{label}: {n} batteries evaluated, {vanished} with missing future months")

        orders = {"random": rng.permutation(n)[:k]}
        for name, fn in FORECASTS.items():
            pred = fn(X, h)
            abs_err = np.abs(pred - actual_level)
            err_rows.append({"cutoff": label, "method": name, "n": n,
                             "mae": abs_err.mean(),
                             "median_rel_err": np.median(abs_err / recent)})
            if name not in NO_FLAG:
                orders[name] = np.argsort(-(1 - pred / recent), kind="stable")[:k]

        classes = np.array(SIZES)[np.digitize(recent, np.quantile(recent, [1 / 3, 2 / 3]))]
        for name, idx in orders.items():
            flagged = np.zeros(n, dtype=bool)
            flagged[idx] = True
            for thr in THRESHOLDS:
                hit = actual_drop >= thr
                flag_rows.append({"cutoff": label, "method": name, "threshold": thr,
                                  "flagged": k, "hits": int(hit[idx].sum()),
                                  "all_hits": int(hit.sum()), "n": n})
                for c in SIZES:
                    in_c = classes == c
                    size_rows.append({"cutoff": label, "method": name, "threshold": thr,
                                      "size_class": c,
                                      "flagged": int((flagged & in_c).sum()),
                                      "hits": int((flagged & in_c & hit).sum()),
                                      "n_class": int(in_c.sum()),
                                      "all_hits": int((in_c & hit).sum())})

    return pd.DataFrame(err_rows), pd.DataFrame(flag_rows), pd.DataFrame(size_rows), notes


def load_lstm(lookback=4):
    import torch
    from train_lstm import WellModel, make_forecast_fn
    model = WellModel()
    model.load_state_dict(torch.load(WEIGHTS))
    return make_forecast_fn(model, lookback)


def make_figure(flags, errs, title, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    color = lambda m: "#9e9e9e" if ROLES[m] == "baseline" else "#1f77b4"
    g = flags.groupby(["method", "threshold"])[["hits", "flagged", "all_hits", "n"]].sum()
    g["precision"] = g["hits"] / g["flagged"]
    g["base_rate"] = g["all_hits"] / g["n"]
    methods = [m for m in ORDER if m in g.index.get_level_values("method")]

    fig, axes = plt.subplots(1, len(THRESHOLDS) + 1, figsize=(17, 4.4))
    for ax, thr in zip(axes[:-1], THRESHOLDS):
        ax.bar(methods, [g.loc[(m, thr), "precision"] for m in methods],
               color=[color(m) for m in methods])
        ax.axhline(g.loc[(methods[0], thr), "base_rate"], linestyle="--", color="black")
        ax.set_title(f"Dropped {int(thr * 100)}% or more")
        ax.tick_params(axis="x", rotation=45)
    axes[0].set_ylabel("Share of flagged batteries that really dropped")

    err = errs.groupby("method")["median_rel_err"].mean()
    em = [m for m in ORDER if m in err.index]
    axes[-1].bar(em, [err[m] for m in em], color=[color(m) for m in em])
    axes[-1].set_title("Forecast error")
    axes[-1].set_ylabel("Median error relative to recent level")
    axes[-1].tick_params(axis="x", rotation=45)

    fig.suptitle(title)
    fig.legend(handles=[Patch(color="#9e9e9e", label="baseline"),
                        Patch(color="#1f77b4", label="candidate"),
                        Line2D([0], [0], color="black", linestyle="--",
                               label="base rate (all batteries)")],
               loc="lower center", ncol=3, fontsize=9, frameon=False)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", default="data/processed/oil_single_well_history.csv")
    p.add_argument("--test-start", default="2026-01")
    p.add_argument("--horizon", type=int, default=3)
    p.add_argument("--missing-as-zero", action="store_true",
                   help="treat batteries that stop reporting as producing zero")
    a = p.parse_args()
    suffix = "-missing-as-zero" if a.missing_as_zero else "-excluded"

    path = Path(a.input)
    wide = build_wide(pd.read_csv(path if path.is_absolute() else ROOT / path, low_memory=False))
    print(f"{wide.shape[0]} batteries, months {wide.columns[0]:%Y-%m} to {wide.columns[-1]:%Y-%m}")

    if WEIGHTS.exists():
        FORECASTS["lstm"] = load_lstm()
        print("LSTM weights found: scoring the LSTM as well")

    errs, flags, sizes, notes = evaluate(wide, pd.Timestamp(a.test_start), a.horizon, a.missing_as_zero)
    print("\n".join(notes))

    err_sum = ordered_methods(errs.groupby("method")[["mae", "median_rel_err"]].mean().round(4))
    err_sum.insert(0, "role", [ROLES[m] for m in err_sum.index])

    flag_sum = ordered_methods(add_rates(
        flags.groupby(["method", "threshold"])[["hits", "flagged", "all_hits", "n"]].sum(),
        "hits", "flagged", "n",
    ))
    flag_sum.insert(0, "role", [ROLES[m] for m in flag_sum.index.get_level_values("method")])

    w = flags[flags["threshold"] == 0.2].assign(lift=lambda d: ((d["hits"] / d["flagged"]) / (d["all_hits"] / d["n"])).round(2))
    win_sum = w.pivot(index="cutoff", columns="method", values="lift")
    win_sum = win_sum[[m for m in ORDER if m in win_sum.columns]]

    z = sizes[sizes["threshold"] == 0.2].groupby(["method", "size_class"])[
        ["flagged", "hits", "n_class", "all_hits"]].sum()
    size_sum = ordered_methods(add_rates(z.reindex(SIZES, level="size_class"),
                                         "hits", "flagged", "n_class"))

    sections = [
        ("Forecast error", err_sum),
        ("Flagging", flag_sum),
        ("Lift per window (20% drop)", win_sum),
        ("By battery size (20% drop)", size_sum),
    ]
    for title, tbl in sections:
        print(f"\n{title}:\n{tbl}")

    EVIDENCE.mkdir(parents=True, exist_ok=True)
    mode = "missing months counted as zero" if a.missing_as_zero else "batteries with missing future months excluded"
    md_body = "\n\n".join(f"## {title}\n\n```\n{tbl.to_string()}\n```" for title, tbl in sections)
    (EVIDENCE / f"evaluation-results{suffix}.md").write_text(
        f"# Evaluation results\n\nTest start {a.test_start}, horizon {a.horizon} months, "
        f"{mode}.\n\nBaselines are the simple reference points; candidates are the "
        f"methods tested against them.\n\n{md_body}\n\n## Windows\n\n"
        + "\n".join(f"- {n}" for n in notes) + "\n",
        encoding="utf-8",
    )
    make_figure(flags, errs, f"Results ({mode})", EVIDENCE / f"results{suffix}.png")
    print(f"\nwrote evidence/evaluation-results{suffix}.md and evidence/results{suffix}.png")


if __name__ == "__main__":
    main()