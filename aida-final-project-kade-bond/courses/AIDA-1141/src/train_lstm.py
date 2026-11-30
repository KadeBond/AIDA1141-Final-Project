import argparse
from pathlib import Path

import numpy as np
import pandas
import torch
import torch.nn as nn
import torch.optim as optim
import torch.utils.data as data
from sklearn.model_selection import train_test_split

from evaluate_methods import build_wide

ROOT = Path(__file__).resolve().parent.parent


class WellModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(input_size=1, hidden_size=50, num_layers=1, batch_first=True)
        self.linear = nn.Linear(50, 1)

    def forward(self, x):
        x, _ = self.lstm(x)
        x = self.linear(x)
        return x


def make_windows(grid, lookback):
    """
    grid: batteries x consecutive months (NaN = missing).
    Returns X, y of shape (N, lookback, 1); y is X shifted one month ahead.
    Each window is divided by the mean of its INPUT months, so the model learns
    relative change, not battery size. Windows with a missing month are skipped.
    """
    X, y = [], []
    for row in grid:
        for i in range(len(row) - lookback):
            w = row[i:i + lookback + 1]
            if np.isnan(w).any():
                continue
            scale = w[:lookback].mean()
            if scale <= 0:
                continue
            w = w / scale
            X.append(w[:lookback])
            y.append(w[1:])
    X = np.array(X, dtype=np.float32)[..., None]
    y = np.array(y, dtype=np.float32)[..., None]
    return X, y


def make_forecast_fn(model, lookback):
    """
    Wrap the trained model as f(X, h) for evaluate_methods.py: predict h months
    by feeding each prediction back in, and return the mean predicted level on
    each battery's own scale.
    """
    def forecast(X, h):
        recent = X[:, -lookback:]
        scale = recent.mean(axis=1, keepdims=True)
        win = (recent / scale).astype(np.float32)
        preds = []
        model.eval()
        with torch.no_grad():
            for _ in range(h):
                out = model(torch.tensor(win)[..., None])[:, -1, 0].numpy()
                preds.append(out)
                win = np.concatenate([win[:, 1:], out[:, None]], axis=1)
        return np.clip(np.mean(preds, axis=0) * scale[:, 0], 0, None)

    return forecast


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file", nargs="?", default="data/processed/oil_single_well_history.csv",
                        help="Input CSV file")
    args = parser.parse_args()

    lookback = 4
    df = pandas.read_csv(ROOT / args.input_file, low_memory=False)

    # 2026 is the test period (scored by evaluate_methods.py), so never train on it
    wide = build_wide(df[df["ProductionMonth"] < "2026-01"])

    # split by battery id so one battery's months never sit in two sets
    tv_ids, _ = train_test_split(wide.index.to_numpy(), test_size=0.1, random_state=42)
    train_ids, valid_ids = train_test_split(tv_ids, test_size=0.2, random_state=42)

    # month-aligned windows, each divided by its own recent level, gaps skipped
    X_train, y_train = make_windows(wide.loc[train_ids].to_numpy(float), lookback)
    X_valid, y_valid = make_windows(wide.loc[valid_ids].to_numpy(float), lookback)
    X_train, y_train, X_valid, y_valid = map(torch.tensor, (X_train, y_train, X_valid, y_valid))
    print("windows:", len(X_train), "train,", len(X_valid), "valid")
    print("NaN check:", torch.isnan(X_train).any().item(), torch.isnan(y_train).any().item())

    model = WellModel()
    optimizer = optim.Adam(model.parameters())
    loss_fn = nn.MSELoss()
    loader = data.DataLoader(data.TensorDataset(X_train, y_train), shuffle=True, batch_size=8)

    n_epochs = 100
    n_batch = 100
    for epoch in range(n_epochs):
        model.train()
        for batch, (X_batch, y_batch) in enumerate(loader):
            if batch == n_batch: break
            y = model(X_batch)
            loss = loss_fn(y, y_batch)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

        if epoch % 10 != 0:
            continue
        model.eval()
        with torch.no_grad():
            y = model(X_train)
            train_rmse = loss_fn(y, y_train).sqrt()
            y = model(X_valid)
            valid_rmse = loss_fn(y, y_valid).sqrt()
        print(f"Epoch {epoch}: train RMSE {train_rmse}, valid {valid_rmse}")

    # "same as last month" on the same validation windows, for reference
    print("last-month baseline RMSE (valid):", float(((X_valid - y_valid) ** 2).mean().sqrt()))

    # save the weights so evaluate_methods.py can score the model on 2026
    # (data/processed/ is not committed to git)
    weights = ROOT / "data" / "processed" / "lstm.pt"
    weights.parent.mkdir(parents=True, exist_ok=True)
    torch.save(model.state_dict(), weights)
    print("saved", weights)