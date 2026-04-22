from pathlib import Path
import pandas as pd

from config import BaseConfig, baseline_scenario, three_child_scenario
from simulation import ShanxiPopulationSimulator
from visualize import save_line_chart, save_single_scenario_line_chart


def main() -> None:
    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)

    simulator = ShanxiPopulationSimulator(BaseConfig())
    baseline = simulator.run_scenario(baseline_scenario)
    policy = simulator.run_scenario(three_child_scenario)

    all_df = pd.concat([baseline, policy], ignore_index=True)
    all_df.to_csv(out_dir / "山西人口模拟结果.csv", index=False, encoding="utf-8-sig")

    summary_rows = []
    for year in [2020, 2025, 2030, 2040, 2050]:
        b = baseline.loc[baseline["年份"] == year].iloc[0]
        p = policy.loc[policy["年份"] == year].iloc[0]
        summary_rows.append({
            "年份": year,
            "基准情景总人口_万人": round(float(b["总人口_万人"]), 2),
            "三孩政策情景总人口_万人": round(float(p["总人口_万人"]), 2),
            "总人口差值_万人": round(float(p["总人口_万人"] - b["总人口_万人"]), 2),
            "基准情景出生人口_万人": round(float(b["出生人口_万人"]), 2),
            "三孩政策情景出生人口_万人": round(float(p["出生人口_万人"]), 2),
            "基准情景自然增长人口_万人": round(float(b["自然增长人口_万人"]), 2),
            "三孩政策情景自然增长人口_万人": round(float(p["自然增长人口_万人"]), 2),
        })

    pd.DataFrame(summary_rows).to_csv(out_dir / "关键年份汇总.csv", index=False, encoding="utf-8-sig")

    save_line_chart(
        baseline,
        policy,
        "总人口_万人",
        "山西省总人口趋势模拟",
        "总人口（万人）",
        out_dir / "1_总人口趋势.png",
        annotate_years=[2020, 2030, 2050]
    )
    save_line_chart(
        baseline,
        policy,
        "出生人口_万人",
        "出生人口变化对比",
        "出生人口（万人）",
        out_dir / "2_出生人口对比.png",
        annotate_years=[2022, 2025, 2035]
    )
    save_line_chart(
        baseline,
        policy,
        "自然增长人口_万人",
        "自然增长人口对比",
        "自然增长人口（万人）",
        out_dir / "3_自然增长对比.png",
        annotate_years=[2025, 2035, 2050]
    )
    save_line_chart(
        baseline,
        policy,
        "老龄化比例",
        "老龄化比例趋势",
        "老龄化比例",
        out_dir / "4_老龄化趋势.png",
        annotate_years=[2020, 2035, 2050]
    )
    save_line_chart(
        baseline,
        policy,
        "净迁移人口_万人",
        "人口净流出趋势",
        "净迁移人口（万人）",
        out_dir / "5_人口净流出趋势.png",
        annotate_years=[2020, 2030, 2050]
    )
    save_single_scenario_line_chart(
        policy,
        "政策效应",
        "三孩政策边际效应衰减示意",
        "政策效应指数",
        out_dir / "6_三孩政策边际效应.png"
    )


    print("已生成输出目录：", out_dir.resolve())


if __name__ == "__main__":
    main()
