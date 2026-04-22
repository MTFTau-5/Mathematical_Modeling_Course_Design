from dataclasses import dataclass
from typing import Dict, List
import pandas as pd

from config import BaseConfig, ScenarioConfig
from drivers import (
    economic_index,
    policy_pulse,
    marriage_index,
    fertility_index,
    birth_rate_per_mille,
    death_rate_per_mille,
    net_migration_rate_per_mille,
)


@dataclass
class YearlyState:
    year: int
    scenario: str
    total_population_wan: float
    births_wan: float
    deaths_wan: float
    natural_growth_wan: float
    net_migration_wan: float
    marriage_index: float
    fertility_index: float
    birth_rate_per_mille: float
    death_rate_per_mille: float
    net_migration_rate_per_mille: float
    aging_ratio: float
    childbearing_ratio: float
    policy_effect: float


class ShanxiPopulationSimulator:
    def __init__(self, base_cfg: BaseConfig):
        self.base_cfg = base_cfg

    def _update_aging_ratio(self, aging_ratio: float, net_outflow_per_mille: float) -> float:
        next_value = aging_ratio + 0.0035 + 0.00035 * abs(min(net_outflow_per_mille, 0))
        return min(next_value, 0.38)

    def _update_childbearing_ratio(self, childbearing_ratio: float, aging_ratio: float, net_outflow_per_mille: float) -> float:
        next_value = childbearing_ratio - 0.0022 - 0.0003 * abs(min(net_outflow_per_mille, 0)) - 0.015 * (aging_ratio - 0.16)
        return max(next_value, 0.135)

    def run_scenario(self, scenario: ScenarioConfig) -> pd.DataFrame:
        years = list(range(self.base_cfg.start_year, self.base_cfg.end_year + 1))
        total_population = self.base_cfg.initial_total_population_wan
        aging_ratio = self.base_cfg.initial_aging_ratio
        childbearing_ratio = self.base_cfg.initial_childbearing_ratio

        rows: List[Dict] = []

        for year in years:
            economic = economic_index(year, scenario, self.base_cfg.start_year)
            policy_effect = policy_pulse(year, scenario)
            marriage_idx = marriage_index(economic, scenario.house_price_burden_index, scenario.employment_uncertainty_index, aging_ratio)
            fertility_idx = fertility_index(
                economic=economic,
                marriage_rate=marriage_idx,
                childraising_cost=scenario.childraising_cost_index,
                employment_uncertainty=scenario.employment_uncertainty_index,
                policy_effect=policy_effect,
                childbearing_ratio=childbearing_ratio
            )

            birth_rate = birth_rate_per_mille(fertility_idx, policy_effect, year, self.base_cfg.start_year)
            death_rate = death_rate_per_mille(aging_ratio, year, self.base_cfg.start_year)
            net_migration_rate = net_migration_rate_per_mille(economic, scenario, year, self.base_cfg.start_year)

            births = total_population * birth_rate / 1000.0
            deaths = total_population * death_rate / 1000.0
            net_migration = total_population * net_migration_rate / 1000.0
            natural_growth = births - deaths

            # Build row dict with Chinese keys to preserve output format
            rows.append({
                "年份": year,
                "场景": scenario.scenario_name,
                "总人口_万人": total_population,
                "出生人口_万人": births,
                "死亡人口_万人": deaths,
                "自然增长人口_万人": natural_growth,
                "净迁移人口_万人": net_migration,
                "结婚率指数": marriage_idx,
                "生育率指数": fertility_idx,
                "出生率_千分比": birth_rate,
                "死亡率_千分比": death_rate,
                "净迁移率_千分比": net_migration_rate,
                "老龄化比例": aging_ratio,
                "育龄人口比例": childbearing_ratio,
                "政策效应": policy_effect,
            })

            total_population = total_population + natural_growth + net_migration
            aging_ratio = self._update_aging_ratio(aging_ratio, net_migration_rate)
            childbearing_ratio = self._update_childbearing_ratio(childbearing_ratio, aging_ratio, net_migration_rate)

        return pd.DataFrame(rows)
