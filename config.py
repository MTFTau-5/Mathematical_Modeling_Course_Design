from dataclasses import dataclass


@dataclass
class BaseConfig:
    start_year: int = 2020
    end_year: int = 2050
    initial_total_population_wan: float = 3491.56
    initial_aging_ratio: float = 0.168
    initial_childbearing_ratio: float = 0.235


@dataclass
class ScenarioConfig:
    scenario_name: str
    economic_growth_base: float
    house_price_burden_index: float
    childraising_cost_index: float
    employment_uncertainty_index: float
    net_outflow_rate_per_mille: float
    three_child_policy_strength: float = 0.0
    three_child_policy_start_year: int = 2022
    three_child_policy_decay: float = 0.20


baseline_scenario = ScenarioConfig(
    scenario_name="基准情景",
    economic_growth_base=0.028,
    house_price_burden_index=1.00,
    childraising_cost_index=1.00,
    employment_uncertainty_index=1.00,
    net_outflow_rate_per_mille=-2.30,
    three_child_policy_strength=0.0
)

three_child_scenario = ScenarioConfig(
    scenario_name="三孩政策情景",
    economic_growth_base=0.028,
    house_price_burden_index=1.00,
    childraising_cost_index=0.97,
    employment_uncertainty_index=0.98,
    net_outflow_rate_per_mille=-2.15,
    three_child_policy_strength=1.55,
    three_child_policy_start_year=2022,
    three_child_policy_decay=0.22
)
