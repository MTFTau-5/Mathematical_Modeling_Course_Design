import math
from config import ScenarioConfig


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def economic_index(year: int, cfg: ScenarioConfig, start_year: int) -> float:
    t = year - start_year
    return 1.0 + cfg.economic_growth_base * t


def policy_pulse(year: int, cfg: ScenarioConfig) -> float:
    if cfg.three_child_policy_strength <= 0 or year < cfg.three_child_policy_start_year:
        return 0.0
    t = year - cfg.three_child_policy_start_year
    return cfg.three_child_policy_strength * math.exp(-cfg.three_child_policy_decay * t)


def marriage_index(economic: float, house_price_burden: float, employment_uncertainty: float, aging_ratio: float) -> float:
    value = (
        0.56
        + 0.11 * (economic - 1.0)
        - 0.10 * (house_price_burden - 1.0)
        - 0.09 * (employment_uncertainty - 1.0)
        - 0.32 * (aging_ratio - 0.16)
    )
    return clamp(value, 0.22, 0.78)


def fertility_index(
    economic: float,
    marriage_rate: float,
    childraising_cost: float,
    employment_uncertainty: float,
    policy_effect: float,
    childbearing_ratio: float
) -> float:
    value = (
        0.48
        + 0.42 * (marriage_rate - 0.50)
        + 0.07 * (economic - 1.0)
        - 0.13 * (childraising_cost - 1.0)
        - 0.08 * (employment_uncertainty - 1.0)
        + 0.07 * policy_effect
        - 0.85 * (0.235 - childbearing_ratio)
    )
    return clamp(value, 0.20, 0.72)


def birth_rate_per_mille(fertility_index_val: float, policy_effect: float, year: int, start_year: int) -> float:
    t = year - start_year
    base = 7.6 - 0.14 * t
    value = base + 4.1 * (fertility_index_val - 0.45) + 0.65 * policy_effect
    return clamp(value, 3.2, 8.6)


def death_rate_per_mille(aging_ratio: float, year: int, start_year: int) -> float:
    t = year - start_year
    value = 7.7 + 0.10 * t + 7.5 * (aging_ratio - 0.16)
    return clamp(value, 7.3, 12.8)


def net_migration_rate_per_mille(economic: float, cfg: ScenarioConfig, year: int, start_year: int) -> float:
    t = year - start_year
    value = cfg.net_outflow_rate_per_mille + 0.10 * (economic - 1.0) + 0.01 * t
    return clamp(value, -3.2, -0.4)
