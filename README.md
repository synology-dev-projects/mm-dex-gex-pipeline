# `mm-dex-gex-pipeline`

A scheduled Market Maker (MM) Delta Exposure (DEX) and Gamma Exposure (GEX) ETL pipeline designed to extract institutional options exposure, calculate regime shifts, zero-gamma flip points, and Call/Put walls, and persist historical dealer positioning into the database.

---

## 🏛️ Architecture & Modules

```
mm-dex-gex-pipeline/
├── src/
│   ├── extract.py         # Interfaces with TradingEdge via common-lib connectors
│   ├── transform.py       # Cleans and standardizes options Greeks & strikes
│   └── load.py            # Persists options snapshots to database
├── tests/                 # Unit & integration tests
├── Dockerfile             # Container definition
└── README.md
```

---

## 🎯 Design Goals

1. **Institutional Market-Maker Tracking**:
   - Continuously monitors net delta and gamma positioning across key market ETFs (SPY, QQQ, IWM) and high-beta single stocks.
2. **Deterministic Data Pipeline**:
   - Standardized extract-transform-load pipeline adhering to the `etl-pipeline-template` blueprint.
3. **Common-Lib Integration**:
   - Direct integration with `common_lib.connectors.tradingedge.dexgex` for verified options math and calculation stability.