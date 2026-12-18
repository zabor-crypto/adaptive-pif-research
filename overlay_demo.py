"""Illustrative portfolio-overlay controls, using cents for cash and prices."""

from dataclasses import asdict, dataclass
import json
from statistics import mean


@dataclass(frozen=True)
class Book:
    cash: int
    equity_units: int
    futures_contracts: int


@dataclass(frozen=True)
class Mandate:
    max_short: int
    no_trade_band: int
    contract_multiplier: int
    margin_bps: int
    fee_per_contract: int


def rebalance(book, mandate, desired_short, decision_tick, fill_tick, future_mark):
    if not 0 <= desired_short <= mandate.max_short:
        raise ValueError("requested short is outside the mandate")
    if future_mark <= 0:
        raise ValueError("a positive futures mark is required")
    target = -desired_short
    delta = target - book.futures_contracts
    if abs(delta) <= mandate.no_trade_band:
        target, delta = book.futures_contracts, 0
    if delta and fill_tick <= decision_tick:
        raise ValueError("execution must follow the decision")
    cash_after_fee = book.cash - abs(delta) * mandate.fee_per_contract
    gross_notional = abs(target) * future_mark * mandate.contract_multiplier
    margin = (gross_notional * mandate.margin_bps + 9_999) // 10_000
    if cash_after_fee < margin:
        raise ValueError("insufficient cash after fees to reserve margin")
    return Book(cash_after_fee, book.equity_units, target), margin


def scenario_expected_shortfall(book, mandate, shocks, tail_count):
    if not 1 <= tail_count <= len(shocks):
        raise ValueError("invalid tail size")
    losses = sorted((-(book.equity_units * equity_shock + book.futures_contracts
                        * mandate.contract_multiplier * futures_shock)
                     for equity_shock, futures_shock in shocks), reverse=True)
    return mean(losses[:tail_count])


if __name__ == "__main__":
    book = Book(cash=200_000, equity_units=50, futures_contracts=0)
    mandate = Mandate(max_short=4, no_trade_band=1, contract_multiplier=10,
                      margin_bps=1_200, fee_per_contract=125)
    filled, margin = rebalance(book, mandate, 3, decision_tick=1, fill_tick=2, future_mark=2_000)
    shocks = [(-350, -250), (-250, -200), (120, 100), (280, 320)]
    print(json.dumps({"synthetic": True, "book_before": asdict(book), "book_after": asdict(filled),
                      "reserved_margin_cents": margin,
                      "scenario_tail_loss_cents": scenario_expected_shortfall(filled, mandate, shocks, 2)},
                     indent=2, sort_keys=True))
