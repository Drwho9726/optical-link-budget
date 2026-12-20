# optical-link-budget

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

Analytical IM/DD OOK optical link budget and BER model. 解析式 IM/DD OOK 光链路预算与误码率模型。

Analytical IM/DD OOK link budget and BER model with reproducible scripts. 解析式 IM/DD OOK 光链路预算与误码率模型，含可复现脚本；全部结果为解析/仿真，无实测。

## Model / 模型

- OOK with average received power `P_avg`, extinction ratio `r = P1/P0`: `P1 = 2 P_avg r/(r+1)`, `P0 = 2 P_avg/(r+1)`.
- Photocurrent `I = R·P + I_dark`; noise bandwidth `B = 0.7·R_b`.
- Shot variance `2qIB`, thermal variance `4kTB/R_L·F`; `BER = ½ erfc(Q/√2)`, `Q = (I1−I0)/(σ1+σ0)`.
- Sensitivity: bisection on `P_avg` for target BER.
- Extinction penalty: numerical (finite r vs r=60 dB) plus thermal-limited closed form `10·log10((r+1)/(r−1))` as reference.
- Dispersion limit (source-spectral-width): `B·L ≤ 1/(4|D|·σ_λ)`.

## Run / 运行

```bash
pip install numpy pytest
python link_budget.py     # writes results/*.csv, results/link_budget_example.json
pytest -q
```

CI (GitHub Actions) runs both and uploads `results/` as an artifact.

## Results (this run) / 本次运行结果

| R_b (Gb/s) | Sensitivity @ BER 1e-9 (dBm) |
|---|---|
| 2.5 | −23.56 |
| 10 | −20.54 |
| 25 | −18.53 |

Example link: 0 dBm launch − 8 dB fiber (40 km × 0.2 dB/km) − 1 dB connectors − 0.4 dB splices − 3 dB margin = **−12.4 dBm** received; margin over 10 Gb/s sensitivity = **8.14 dB**.
Extinction penalty at 10 Gb/s, r = 6 dB: numerical **2.248 dB**, closed-form reference 2.230 dB.
Dispersion B·L limit at D = 17 ps/(nm·km): DFB σ_λ=0.1 nm → 147.06 Gb/s·km; LED σ_λ=3 nm → 4.90 Gb/s·km.

## Limitations / 局限

Receiver-noise-limited analytical model; no ISI, no chirp, no APD excess-noise factor, no full-wave or hardware validation. Parameters are typical datasheet-order values, stated in code. 解析模型，不含 ISI/啁啾/APD 过剩噪声，无硬件验证。

## License

[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE) (`LicenseRef-MITNC-1.0`). Archive releases on Zenodo for a citable DOI (see `.zenodo.json`).

## Repository layout

```text
optical-link-budget/
├── link_budget.py
├── test_link_budget.py
├── results/
├── docs/
│   ├── SCOPE.md
│   └── technical-report.md
├── .github/workflows/ci.yml
├── LICENSE / NOTICE.md / CITATION.cff
└── pyproject.toml / requirements*.txt
```

See `docs/SCOPE.md` and `docs/technical-report.md`.
