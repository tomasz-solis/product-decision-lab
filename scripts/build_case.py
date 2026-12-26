"""Fill the numbers in one-decision.html from the three engines, or check they still match.

Needs the three app repos next to this one. Experiment Architect's environment plus PyYAML has every
package the engines use, so run it from this folder like this:

    uv run --project ../experiment-architect --with pyyaml python scripts/build_case.py
    uv run --project ../experiment-architect --with pyyaml python scripts/build_case.py --check

``--check`` writes nothing and fails if a number on the page is out of date.
"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import pandas as pd

LAB = Path(__file__).resolve().parents[1]
PAGE = LAB / "one-decision.html"
PDU = LAB.parent / "product-decision-under-uncertainty"
for repo in (PDU, LAB.parent / "experiment-architect", LAB.parent / "measurement-maturity-framework"):
    sys.path.append(str(repo))

from mmf.quick_check import check_decision  # noqa: E402
from simulator.analytics import (  # noqa: E402
    OPTION_COLUMNS,
    decision_diagnostics,
    summarize_results,
    value_of_information,
)
from simulator.config import (  # noqa: E402
    get_decision_policy,
    get_simulation_settings,
    load_config,
    parse_param_specs,
)
from simulator.pilot import Pilot, pilot_value  # noqa: E402
from simulator.policy import select_recommendation  # noqa: E402
from simulator.simulation import run_simulation  # noqa: E402
from stats.power import plan_duration  # noqa: E402

CONFIG = PDU / "simulator" / "config.yaml"

# Set by judgment for this page. The page says so.
PILOT_ORDERS = 400
MANY_ORDERS = 20_000
CLOSE, USUAL, LOOSE = 0.02, 0.05, 0.10  # how far a pilot typically lands from the full launch
SHARE_OF_ORDERS_IN_PILOT = 0.10
DAYS_FOR_A_SECOND_ORDER = 14
FLATTERED_BY = 0.10
USERS_ADOPTING, ORDER_RATIO = 0.30, 2.0
WAITS = range(5)
DAYS_PER_MONTH = 365 / 12


def main() -> int:
    """Rebuild or check the page. Returns the process exit code."""

    values, widths = compute()
    page = PAGE.read_text(encoding="utf-8")
    filled = fill(page, values, widths)
    if "--check" in sys.argv[1:]:
        if filled != page:
            print("one-decision.html is out of date. Run scripts/build_case.py.")
            return 1
        print(f"one-decision.html matches the engines ({len(values) + len(widths)} values).")
        return 0
    PAGE.write_text(filled, encoding="utf-8", newline="\n")
    print("\n".join(f"{key}: {value}" for key, value in {**values, **widths}.items()))
    return 0


def compute() -> tuple[dict[str, str], dict[str, float]]:
    """Run the case. Returns the page's texts and its bar positions."""

    config = load_config(CONFIG)
    policy = get_decision_policy(config)
    worlds = run_simulation(CONFIG)
    summary = summarize_results(worlds)
    today = summary.set_index("option")["mean_value_eur"]
    pick = select_recommendation(summary, decision_diagnostics(worlds), policy)

    # The engine must still give the run the PDU repo has published.
    published = json.loads((PDU / "artifacts/case_study/recommendation.json").read_text("utf-8"))
    require(round(pick.selected_mean_value_eur) == round(published["selected_mean_value_eur"]),
            "this environment does not reproduce PDU's published run")
    require(pick.selected_option == "stabilize_core", "the page says Stabilize Core is the pick")
    require(pick.eligible_option_count == 0, "the page says no option is inside the limits")

    worth = {row["parameter"]: row["evppi_eur"] for row in value_of_information(worlds)["evppi_rows"]}
    require(max(worth, key=worth.get) == "extension_uptake", "uptake must be worth most to learn")
    require(round(worth["do_nothing_drift_cost_eur"]) == 0, "drift cost must be worth nothing")

    def gain(orders: int, miss: float, lift: float = 0.0, later: pd.DataFrame | None = None):
        return pilot_value(worlds, "extension_uptake", Pilot(orders, miss, lift), policy,
                           payoffs_after_pilot=later)

    usual = gain(PILOT_ORDERS, USUAL)
    loose, close = gain(PILOT_ORDERS, LOOSE), gain(PILOT_ORDERS, CLOSE)
    loose_big = gain(MANY_ORDERS, LOOSE)
    waits = [
        gain(PILOT_ORDERS, USUAL, later=delayed(config, 7 * week / DAYS_PER_MONTH)).gain_eur
        for week in WAITS
    ]
    last_good = max(week for week in WAITS if waits[week] > 0)
    require(last_good == 2 and waits[3] < 0, "the page says the pilot stops paying in week three")
    require(loose_big.gain_eur - loose.gain_eur < 0.1 * (close.gain_eur - loose.gain_eur),
            "the page says a closer pilot beats a bigger one")

    volume = float(get_simulation_settings(config)["annual_volume"])
    plan = plan_duration(PILOT_ORDERS, volume / 365 * SHARE_OF_ORDERS_IN_PILOT,
                         DAYS_FOR_A_SECOND_ORDER)
    months = plan["total_days"] / DAYS_PER_MONTH
    paused = gain(PILOT_ORDERS, USUAL, later=delayed(config, months)).gain_eur
    require(paused < 0, "the page says pausing for the whole pilot loses money")

    spent, started = stabilize_started(config, worlds, months)
    beside = gain(PILOT_ORDERS, USUAL, later=started)
    flattered = gain(PILOT_ORDERS, USUAL, lift=FLATTERED_BY, later=started)
    require(beside.gain_eur > 0, "the page says piloting beside Stabilize Core pays")
    require(flattered.gain_eur < 0, "the page says a flattered pilot is worse than none")
    switch = beside.switch_reading
    require(switch is not None and usual.switch_reading < switch, "starting must raise the bar")
    require(0.30 < switch < 0.45, "the page's two what-if readings")

    of_orders = USERS_ADOPTING * ORDER_RATIO / (USERS_ADOPTING * ORDER_RATIO + 1 - USERS_ADOPTING)
    require(USERS_ADOPTING < switch < of_orders, "the page says the definition changes the pick")
    ticked = dict.fromkeys(("owner", "query", "tests", "tracking", "guardrail", "review"), True)

    ahead = today["feature_extension"] - today["do_nothing"]
    after = after_stabilize(config).mean()
    behind = after["feature_extension"] - after["do_nothing"]
    require(ahead > 0 > behind, "the page says the runner-up expires")

    switches = json.loads((PDU / "artifacts/case_study/assumption_switches.json").read_text("utf-8"))
    ceiling = worth["extension_uptake"]
    values = {
        "pick_ev": euros(today["stabilize_core"]),
        "second_ev": euros(today["feature_extension"]),
        "miss": euros(-pick.selected_downside_slack_eur),
        "ceiling": euros(ceiling),
        "drift_worth": euros(worth["do_nothing_drift_cost_eur"]),
        "metric_verdict": check_decision(**ticked).headline,
        "share_users": percent(USERS_ADOPTING),
        "share_orders": percent(of_orders),
        "usual": euros(usual.gain_eur),
        "loose": euros(loose.gain_eur),
        "loose_big": euros(loose_big.gain_eur),
        "close": euros(close.gain_eur),
        "more_orders": euros(shown(loose_big.gain_eur) - shown(loose.gain_eur)),
        "closer": euros(shown(close.gain_eur) - shown(loose.gain_eur)),
        "better_next": euros(shown(usual.gain_eur) - shown(loose.gain_eur)),
        **{f"wait_{week}": euros(waits[week]) for week in WAITS},
        "week_cost": euros((waits[0] - waits[4]) / 4),
        "days": str(plan["total_days"]),
        "enrol_days": str(plan["enrolment_days"]),
        "paused": euros(paused),
        "beside": euros(beside.gain_eur),
        "spent": euros(spent),
        "switch": percent(switch),
        "switch_unstarted": percent(usual.switch_reading),
        "published_switch": switch_point(switches, "extension_uptake"),
        "read_high": percent(beside.mean_reading_if_switched),
        "truth_high": percent(beside.mean_truth_if_switched),
        "flattered": euros(-flattered.gain_eur),
        "ahead": euros(ahead),
        "behind": euros(-behind),
        "late": switch_point(switches, "stabilize_core_launch_delay_months"),
        "removes": switch_point(switches, "stabilize_failure_reduction"),
    }
    widths = {
        "w_loose": 100 * loose.gain_eur / ceiling,
        "w_loose_big": 100 * loose_big.gain_eur / ceiling,
        "w_close": 100 * close.gain_eur / ceiling,
        **{f"w_wait_{week}": 100 * abs(waits[week]) / 100_000 for week in WAITS},
    }
    return values, widths


def delayed(config: dict, months: float) -> pd.DataFrame:
    """The same worlds with every launch ``months`` later and the two years still fixed."""

    overrides = {
        name: {"low": spec.low + months, "mode": spec.mode + months, "high": spec.high + months}
        for name, spec in parse_param_specs(config).items()
        if name.endswith("_launch_delay_months")
    }
    return run_simulation(CONFIG, param_overrides=overrides)


def stabilize_started(
    config: dict, worlds: pd.DataFrame, months: float
) -> tuple[float, pd.DataFrame]:
    """Payoffs after ``months`` if Stabilize Core starts at once, and the average spend by then.

    Its launch doesn't slip. Every other option starts late and also carries what was spent,
    taking the build cost as spread evenly until launch.
    """

    later = delayed(config, months)
    later["stabilize_core"] = worlds["stabilize_core"]
    cost = (worlds["stabilize_core_upfront_cost_eur"]
            * worlds["stabilize_core_cost_overrun_multiplier"])
    spent = cost * months / worlds["stabilize_core_launch_delay_months"]
    others = [option for option in OPTION_COLUMNS if option != "stabilize_core"]
    later[others] = later[others].sub(spent, axis=0)
    return float(spent.mean()), later


def after_stabilize(config: dict) -> pd.DataFrame:
    """Payoffs for a fresh two years after Stabilize Core removed its typical share of failures."""

    specs = parse_param_specs(config)
    left = 1.0 - specs["stabilize_failure_reduction"].mode
    failures = specs["baseline_failure_rate"]
    scaled = {"low": failures.low * left, "mode": failures.mode * left, "high": failures.high * left}
    return run_simulation(CONFIG, param_overrides={"baseline_failure_rate": scaled})[OPTION_COLUMNS]


def switch_point(switches: list[dict], parameter: str) -> str:
    """The published value at which the pick changes, rounded so that it still changes it."""

    row = next(item for item in switches if item["parameter"] == parameter)
    outward = math.ceil if row["direction"] == "higher" else math.floor
    if parameter.endswith("_months"):
        return f"{outward(row['switch_value'] * 10) / 10:.1f}"
    return f"{outward(row['switch_value'] * 100)}%"


def fill(page: str, values: dict[str, str], widths: dict[str, float]) -> str:
    """Put every value into its ``data-v`` element and every width into its ``data-w`` one."""

    used: set[str] = set()

    def text(match: re.Match[str]) -> str:
        used.add(match["key"])
        return f"{match['open']}{values[match['key']]}</{match['tag']}>"

    def width(match: re.Match[str]) -> str:
        used.add(match["key"])
        return f'data-w="{match["key"]}" style="--w:{widths[match["key"]]:.1f}%"'

    page = re.sub(r'(?P<open><(?P<tag>\w+)[^>]*\bdata-v="(?P<key>\w+)"[^>]*>)[^<]*</(?P=tag)>', text, page)
    page = re.sub(r'data-w="(?P<key>\w+)" style="[^"]*"', width, page)
    unused = (set(values) | set(widths)) - used
    require(not unused, f"computed but not on the page: {sorted(unused)}")
    return page


def require(holds: bool, claim: str) -> None:
    """Stop if a sentence on the page would no longer be true."""

    if not holds:
        raise SystemExit(f"The page can't be built: {claim}.")


def shown(amount: float) -> int:
    """The amount as the page rounds it, so that differences add up for a reader."""

    return round(amount / 1000) * 1000


def euros(amount: float) -> str:
    thousands = round(amount / 1000)
    return f"{'-' if thousands < 0 else ''}€{abs(thousands)}k" if thousands else "€0"


def percent(share: float | None) -> str:
    assert share is not None
    return f"{share:.0%}"


if __name__ == "__main__":
    raise SystemExit(main())
