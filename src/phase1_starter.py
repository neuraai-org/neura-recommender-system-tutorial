from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from typing import List

import numpy as np
import pandas as pd


@dataclass
class Config:
    n_users: int = 100
    n_items: int = 300
    n_events: int = 5000
    seed: int = 7
    output_dir: str = "data/phase1"


def _now() -> datetime:
    return datetime.utcnow()


def _rand_choice(rng: np.random.Generator, n: int, size: int) -> np.ndarray:
    return rng.integers(0, n, size=size, endpoint=False)


def build_users(cfg: Config, rng: np.random.Generator) -> pd.DataFrame:
    users = pd.DataFrame(
        {
            "user_id": [f"u{idx:05d}" for idx in range(cfg.n_users)],
            "region": rng.choice(["na", "eu", "apac"], size=cfg.n_users),
            "device": rng.choice(["ios", "android", "web"], size=cfg.n_users),
            "created_at": [_now() - timedelta(days=int(x)) for x in rng.integers(1, 365, cfg.n_users)],
        }
    )
    return users


def build_items(cfg: Config, rng: np.random.Generator) -> pd.DataFrame:
    items = pd.DataFrame(
        {
            "item_id": [f"i{idx:06d}" for idx in range(cfg.n_items)],
            "category": rng.choice(["news", "sports", "finance", "music", "tech"], size=cfg.n_items),
            "creator_id": [f"c{idx:05d}" for idx in rng.integers(0, 200, cfg.n_items)],
            "created_at": [_now() - timedelta(days=int(x)) for x in rng.integers(1, 730, cfg.n_items)],
        }
    )
    return items


def build_contexts(cfg: Config, rng: np.random.Generator) -> pd.DataFrame:
    n_contexts = int(cfg.n_events / 5)
    contexts = pd.DataFrame(
        {
            "context_id": [f"ctx{idx:07d}" for idx in range(n_contexts)],
            "surface": rng.choice(["home", "search", "similar", "notif"], size=n_contexts),
            "request_time": [_now() - timedelta(minutes=int(x)) for x in rng.integers(1, 60 * 24, n_contexts)],
            "device": rng.choice(["ios", "android", "web"], size=n_contexts),
        }
    )
    return contexts


def build_events(cfg: Config, rng: np.random.Generator, contexts: pd.DataFrame) -> pd.DataFrame:
    user_ids = [f"u{idx:05d}" for idx in range(cfg.n_users)]
    item_ids = [f"i{idx:06d}" for idx in range(cfg.n_items)]

    event_types = ["impression", "click", "dwell", "add_to_cart", "purchase", "skip"]
    event_weights = [0.6, 0.2, 0.08, 0.06, 0.03, 0.03]

    context_ids = contexts["context_id"].to_numpy()
    events = pd.DataFrame(
        {
            "event_id": [f"e{idx:08d}" for idx in range(cfg.n_events)],
            "user_id": rng.choice(user_ids, size=cfg.n_events),
            "item_id": rng.choice(item_ids, size=cfg.n_events),
            "context_id": rng.choice(context_ids, size=cfg.n_events),
            "event_type": rng.choice(event_types, p=event_weights, size=cfg.n_events),
            "position": rng.integers(1, 50, size=cfg.n_events),
            "event_time": [_now() - timedelta(minutes=int(x)) for x in rng.integers(1, 60 * 24 * 14, cfg.n_events)],
            "value": rng.normal(1.0, 0.3, size=cfg.n_events).clip(0.05, 5.0),
            "source": rng.choice(["algo", "editorial", "ads"], size=cfg.n_events),
        }
    )
    return events


def build_labels(events: pd.DataFrame) -> pd.DataFrame:
    label_map = {
        "purchase": 5.0,
        "add_to_cart": 3.0,
        "click": 1.0,
        "dwell": 0.5,
        "impression": 0.1,
        "skip": 0.05,
    }

    labels = events.copy()
    labels["label_time"] = labels["event_time"]
    labels["y_click"] = (labels["event_type"] == "click").astype(int)
    labels["y_purchase"] = (labels["event_type"] == "purchase").astype(int)
    labels["y_dwell"] = labels["event_type"].eq("dwell").astype(int)
    labels["weight"] = labels["event_type"].map(label_map).fillna(0.1)

    return labels[["user_id", "item_id", "context_id", "label_time", "y_click", "y_purchase", "y_dwell", "weight"]]


def validate_schema(*frames: pd.DataFrame) -> List[str]:
    errors: List[str] = []
    for frame in frames:
        if frame.isnull().any().any():
            errors.append("Found missing values in frame")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-users", type=int, default=100)
    parser.add_argument("--n-items", type=int, default=300)
    parser.add_argument("--n-events", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--output-dir", type=str, default="data/phase1")
    args = parser.parse_args()

    cfg = Config(
        n_users=args.n_users,
        n_items=args.n_items,
        n_events=args.n_events,
        seed=args.seed,
        output_dir=args.output_dir,
    )

    rng = np.random.default_rng(cfg.seed)

    users = build_users(cfg, rng)
    items = build_items(cfg, rng)
    contexts = build_contexts(cfg, rng)
    events = build_events(cfg, rng, contexts)
    labels = build_labels(events)

    errors = validate_schema(users, items, contexts, events, labels)
    if errors:
        raise ValueError(f"Schema validation failed: {errors}")

    output = Path(cfg.output_dir)
    output.mkdir(parents=True, exist_ok=True)

    users.to_csv(output / "users.csv", index=False)
    items.to_csv(output / "items.csv", index=False)
    contexts.to_csv(output / "contexts.csv", index=False)
    events.to_csv(output / "events.csv", index=False)
    labels.to_csv(output / "labels.csv", index=False)

    print(f"Wrote {len(users)} users, {len(items)} items, {len(contexts)} contexts")
    print(f"Wrote {len(events)} events, {len(labels)} labels to {output}")


if __name__ == "__main__":
    main()
