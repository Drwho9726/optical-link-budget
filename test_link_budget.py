from link_budget import (
    ber_ook,
    dispersion_bl_limit,
    extinction_penalty_closed,
    extinction_penalty_numeric,
    sensitivity,
)


def test_ber_monotonic_in_power():
    vals = [ber_ook(p, 10e9) for p in (-30, -25, -20, -15)]
    assert all(a > b for a, b in zip(vals, vals[1:]))


def test_sensitivity_hits_target():
    for rb in (2.5e9, 10e9, 25e9):
        s = sensitivity(rb)
        assert abs(ber_ook(s, rb) - 1e-9) / 1e-9 < 1e-3


def test_penalty_vanishes_and_monotonic():
    assert extinction_penalty_closed(60) < 0.02
    assert (
        extinction_penalty_closed(3)
        > extinction_penalty_closed(10)
        > extinction_penalty_closed(20)
    )


def test_numeric_penalty_positive_and_close_to_closed_form():
    num = extinction_penalty_numeric(10e9, 10)
    closed = extinction_penalty_closed(10)
    assert num > 0
    assert abs(num - closed) < 0.35


def test_dispersion_limit_order():
    assert dispersion_bl_limit(17, 0.1) > 1e11
    assert dispersion_bl_limit(17, 0.1) > dispersion_bl_limit(17, 3.0)


def test_ber_bounds():
    assert 0.0 <= ber_ook(-60, 10e9) <= 0.5
    assert ber_ook(0, 10e9) < 1e-12