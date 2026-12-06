"""IM/DD OOK optical link budget and BER model (analytical, receiver-noise limited).

Models follow standard textbook treatment
(Agrawal, Fiber-Optic Communication Systems): shot + thermal noise at the
receiver, finite extinction ratio, average-power constraint. No measured data.
"""
import csv
import json
import math
import os

import numpy as np

Q_E = 1.602176634e-19
K_B = 1.380649e-23
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def ber_ook(pr_avg_dbm, rb, resp=0.9, i_dark=1e-8, r_load=100.0,
            temp=300.0, ext_db=10.0, noise_fig=1.0):
    """BER of OOK with average received power pr_avg_dbm (dBm)."""
    p_avg = 1e-3 * 10 ** (pr_avg_dbm / 10.0)
    r = 10 ** (ext_db / 10.0)
    p1 = 2 * p_avg * r / (r + 1)
    p0 = 2 * p_avg / (r + 1)
    i1 = resp * p1 + i_dark
    i0 = resp * p0 + i_dark
    b = 0.7 * rb
    var_th = 4 * K_B * temp * b / r_load * noise_fig
    s1 = math.sqrt(2 * Q_E * i1 * b + var_th)
    s0 = math.sqrt(2 * Q_E * i0 * b + var_th)
    q = (i1 - i0) / (s1 + s0)
    return 0.5 * math.erfc(q / math.sqrt(2))


def sensitivity(rb, target=1e-9, **kw):
    lo, hi = -70.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if ber_ook(mid, rb, **kw) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def extinction_penalty_numeric(rb, ext_db, target=1e-9):
    return sensitivity(rb, target, ext_db=ext_db) - sensitivity(rb, target, ext_db=60.0)


def extinction_penalty_closed(ext_db):
    """Thermal-limited closed-form reference: 10*log10((r+1)/(r-1))."""
    r = 10 ** (ext_db / 10.0)
    return 10 * math.log10((r + 1) / (r - 1))


def dispersion_bl_limit(d_ps_nm_km, sigma_nm):
    """Source-spectral-width limit B*L <= 1/(4|D| sigma_lambda), in bit/s * km."""
    return 1.0 / (4 * abs(d_ps_nm_km) * 1e-12 * sigma_nm * 1e-9)


def link_budget_example():
    launch, alpha, length = 0.0, 0.2, 40.0
    conn, splice, margin = 2 * 0.5, 4 * 0.1, 3.0
    pr = launch - alpha * length - conn - splice - margin
    rows = []
    for rb in (2.5e9, 10e9, 25e9):
        rows.append({
            "rb_Gbps": rb / 1e9,
            "pr_dbm": pr,
            "ber_at_pr": ber_ook(pr, rb),
            "sensitivity_1e-9_dbm": sensitivity(rb),
            "margin_db": pr - sensitivity(rb),
        })
    return {"launch_dbm": launch, "fiber_loss_db": alpha * length,
            "connector_loss_db": conn, "splice_loss_db": splice,
            "system_margin_db": margin, "received_dbm": pr, "rows": rows}


def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "sensitivity.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rb_Gbps", "sens_1e-9_dbm", "sens_1e-12_dbm"])
        for rb in (1e9, 2.5e9, 10e9, 25e9, 50e9):
            w.writerow([rb / 1e9, round(sensitivity(rb), 3),
                        round(sensitivity(rb, target=1e-12), 3)])
    with open(os.path.join(OUT, "ber_vs_pr.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pr_avg_dbm", "ber_10Gbps"])
        for pr in np.arange(-40, -4.9, 0.5):
            w.writerow([round(float(pr), 2), ber_ook(float(pr), 10e9)])
    with open(os.path.join(OUT, "extinction_penalty.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ext_db", "penalty_numeric_db", "penalty_closed_form_db"])
        for e in (3, 5, 7, 10, 13, 15, 20):
            w.writerow([e, round(extinction_penalty_numeric(10e9, e), 4),
                        round(extinction_penalty_closed(e), 4)])
    with open(os.path.join(OUT, "dispersion_limit.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source", "sigma_lambda_nm", "D_ps_nm_km", "BL_limit_Gbps_km"])
        for name, sig in (("DFB", 0.1), ("FP-LD", 1.0), ("LED", 3.0)):
            w.writerow([name, sig, 17.0,
                        round(dispersion_bl_limit(17.0, sig) / 1e9, 2)])
    ex = link_budget_example()
    with open(os.path.join(OUT, "link_budget_example.json"), "w") as f:
        json.dump(ex, f, indent=2)
    print(json.dumps(ex, indent=2))
    print("sensitivity 10G @1e-9 dBm:", round(sensitivity(10e9), 2))
    print("extinction penalty 10G, 6dB numeric/closed:",
          round(extinction_penalty_numeric(10e9, 6), 3),
          round(extinction_penalty_closed(6), 3))


if __name__ == "__main__":
    main()