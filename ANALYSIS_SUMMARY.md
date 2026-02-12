# BTC Cross-Currency Basis Analysis — Project Summary

## Overview
Analyzed the cross-currency basis between BTCUSDT and BTCUSD trading pairs to quantify pricing discrepancies and identify statistical anomalies in the crypto derivatives market.

---

## Objective
Quantify basis risk: $b_t = \ln(P_t^{USDT}) - \ln(P_t^{USD})$
- **Positive basis** ($b_t > 0$): BTC trades at premium in USDT
- **Negative basis** ($b_t < 0$): BTC trades at discount in USDT

---

## Data & Methodology

| Parameter | Value |
|-----------|-------|
| **Period** | March 1–21, 2023 (21 consecutive days) |
| **Granularity** | 1-minute candlestick OHLCV |
| **Total Observations** | 30,240 candles (1,440 per day) |
| **Price Data** | Close prices (log returns) |
| **Source** | Aligned CSV: `BTCUSDT_BTCUSD_1m_2023-03-01_2023-03-21_aligned.csv` |

---

## Key Findings

### Basis Statistics
| Metric | Value |
|--------|-------|
| **Mean** | -0.00240 (0.24% avg discount) |
| **Std Dev** | 0.00293 |
| **Min** | -0.01820 (extreme discount) |
| **Max** | +0.00099 (slight premium) |
| **Median** | -0.00226 |

### Distribution Analysis
| Category | Count | Percentage |
|----------|-------|-----------|
| USDT Premium ($b_t > 0$) | 5,276 | 17.4% |
| USDT Discount ($b_t < 0$) | 24,654 | 81.5% |
| No basis ($\|b_t\|$ ≈ 0) | 20 | 0.1% |

### 2-Sigma Analysis
| Metric | Value |
|--------|-------|
| **±1σ Band** | [-0.00533, +0.00054] (68% of data) |
| **±2σ Band** | [-0.00826, +0.00347] (95% of data) |
| **Within 2σ** | 28,108 candles (92.95%) |
| **2σ Outliers** | 1,842 candles (6.09%) — all below lower band |
| **Extreme Range** | -0.01820 to -0.00826 |

**Key Insight**: No observations exceed the upper 2-sigma threshold. All outliers represent extreme **discounts**, indicating systematic USDT underpricing.

---

## Deliverables

### Outputs Generated
1. **`basis_analysis_plot.png`** — Basis series + 1-day rolling mean trend
2. **`basis_2sigma_analysis.png`** — Fancy visualization with confidence bands, dates, and outlier highlighting
3. **`basis_analysis.ipynb`** — Full reproducible analysis notebook (7 cells)

### Notebook Cells
- **Cell 1**: Theory & interpretation (markdown)
- **Cell 2**: Data loading & validation (30,240 × 10 columns)
- **Cell 3**: Basis calculation with descriptive stats
- **Cell 4**: Time-series visualization (optimized for performance)
- **Cell 5**: Summary statistics & interpretation
- **Cell 6**: 2-sigma statistical analysis
- **Cell 7**: Professional visualization with date formatting

---

## Conclusions

1. **Systematic Discount**: BTC trades consistently cheaper in USDT terms (-0.24% mean basis)
2. **Low Volatility**: 93% of observations stay within ±2σ bands — predictable market behavior
3. **Extreme Events**: 1,842 extreme discount periods (6.09%) warrant separate investigation
4. **No Premium Extremes**: Asymmetric distribution — discounts are common, premiums rare
5. **Market Efficiency**: The tight confidence bands suggest efficient arbitrage mechanisms

---

## Technical Stack
- **Language**: Python 3.9.6
- **Libraries**: pandas, numpy, matplotlib
- **Environment**: Virtual environment (`.venv`)
- **Project Structure**: 
  ```
  IAQF/
  ├── data/
  │   ├── raw/BTCUSDT_rawDATA/      (21 daily CSVs)
  │   └── processed/                (combined & aligned data)
  ├── notebooks/basis_analysis.ipynb
  └── scripts/combine_and_analyze.py
  ```

---

## Reproducibility
All analysis is fully reproducible. Run the notebook sequentially or use the provided script:
```bash
python scripts/combine_and_analyze.py
jupyter notebook notebooks/basis_analysis.ipynb
```

---

**Analysis Date**: February 12, 2026  
**Status**: ✅ Complete
