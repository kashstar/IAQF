#!/usr/bin/env python3
"""Combine all CSVs in the folder as BTCUSDT 1m candles, normalize columns, and write a report.

Usage: run in /Users/kashyapnepaliya/Documents/IAQF or adjust BASE_DIR.
"""
from pathlib import Path
import json
import sys

try:
    import pandas as pd
except Exception as e:
    print('pandas is required to run this script:', e)
    sys.exit(1)

BASE_DIR = Path('data/raw/BTCUSDT_rawDATA')
OUT_CSV = Path('data/processed/combined_btcusdt_1m.csv')
OUT_REPORT = Path('data/processed/combined_feature_report.json')

cols = [
    "open_time",
    "open",
    "high",
    "low",
    "close",
    "volume",
    "close_time",
    "quote_asset_volume",
    "number_of_trades",
    "taker_buy_base_asset_volume",
    "taker_buy_quote_asset_volume",
    "ignore",
]

def load_file(path: Path):
    df = pd.read_csv(path, header=None, names=cols, dtype=str)
    # coerce epoch ms -> datetime if possible
    df['open_time'] = pd.to_numeric(df['open_time'], errors='coerce')
    df['close_time'] = pd.to_numeric(df['close_time'], errors='coerce')
    df = df.dropna(subset=['open_time'])
    df['open_time'] = pd.to_datetime(df['open_time'].astype('int64'), unit='ms', utc=True)
    df['close_time'] = pd.to_datetime(df['close_time'].astype('int64'), unit='ms', utc=True)
    return df

def main():
    csvs = sorted(BASE_DIR.glob('*.csv'))
    if not csvs:
        print('No CSV files found in', BASE_DIR)
        return

    parts = []
    for p in csvs:
        try:
            df = load_file(p)
            parts.append(df)
            print('Loaded', p.name, 'rows:', len(df))
        except Exception as e:
            print('Failed to load', p.name, '-', e)

    if not parts:
        print('No data loaded; exiting')
        return

    combined = pd.concat(parts, ignore_index=True)

    # normalize numeric columns
    numeric_cols = [
        'open', 'high', 'low', 'close', 'volume', 'quote_asset_volume',
        'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume'
    ]
    for c in numeric_cols:
        combined[c] = pd.to_numeric(combined[c], errors='coerce')

    combined['number_of_trades'] = pd.to_numeric(combined['number_of_trades'], errors='coerce')
    combined['number_of_trades'] = combined['number_of_trades'].fillna(0).astype(int)

    # drop 'ignore' if present
    if 'ignore' in combined.columns:
        combined = combined.drop(columns=['ignore'])

    # sort and drop exact duplicates
    combined = combined.sort_values('open_time')
    combined = combined.drop_duplicates()
    combined = combined.set_index('open_time')

    # write outputs
    combined.to_csv(OUT_CSV)

    # produce a simple report
    report = {
        'files': [p.name for p in csvs],
        'rows': len(combined),
        'date_range': [str(combined.index.min()), str(combined.index.max())],
        'columns': {}
    }
    for c in combined.columns:
        s = combined[c]
        report['columns'][c] = {
            'dtype': str(s.dtype),
            'missing': int(s.isna().sum()),
            'unique': int(s.nunique(dropna=True)),
            'sample': s.dropna().astype(str).unique()[:5].tolist()
        }

    OUT_REPORT.write_text(json.dumps(report, indent=2))
    print('Wrote', OUT_CSV.name, 'and', OUT_REPORT.name)


if __name__ == '__main__':
    main()
