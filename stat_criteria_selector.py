#!/usr/bin/env python3
"""
stat_criteria_selector.py — автономная CLI-утилита выбора статистического критерия
и расчёта базовых описательных статистик / критерия Манна–Уитни / Спирмена
для ВКР, магистерских и научных статей (SPSS / JASP / Python / ГОСТ 7.32–2017).

Подробный справочник, онлайн-калькулятор валидного процента и помощь с расчётами:
  https://akademsalon.ru/statisticheskiy-analiz-dannyh-spss-jasp.html
  https://akademsalon.ru/uslugi/64/
"""
from __future__ import annotations

import math
import statistics
import sys


MATRIX = {
    ("2_independent", "normal"): (
        "t-критерий Стьюдента для независимых выборок",
        "SPSS: Analyze -> Compare Means -> Independent-Samples T Test | JASP: T-Tests -> Independent Samples",
    ),
    ("2_independent", "non_normal"): (
        "U-критерий Манна–Уитни (Mann–Whitney U)",
        "SPSS: Analyze -> Nonparametric Tests -> Legacy Dialogs -> 2 Independent Samples | JASP: Independent Samples -> Mann-Whitney",
    ),
    ("2_paired", "normal"): (
        "Парный t-критерий Стьюдента (зависимые выборки «до/после»)",
        "SPSS: Analyze -> Compare Means -> Paired-Samples T Test | JASP: T-Tests -> Paired Samples",
    ),
    ("2_paired", "non_normal"): (
        "T-критерий Уилкоксона (Wilcoxon Signed-Rank)",
        "SPSS: Analyze -> Nonparametric Tests -> Legacy Dialogs -> 2 Related Samples | JASP: Paired Samples -> Wilcoxon signed-rank",
    ),
    ("3plus_independent", "normal"): (
        "Однофакторный дисперсионный анализ (One-Way ANOVA)",
        "SPSS: Analyze -> Compare Means -> One-Way ANOVA | JASP: ANOVA -> ANOVA",
    ),
    ("3plus_independent", "non_normal"): (
        "H-критерий Краскела–Уоллиса (Kruskal–Wallis H)",
        "SPSS: Analyze -> Nonparametric Tests -> Legacy Dialogs -> K Independent Samples | JASP: ANOVA -> Kruskal-Wallis",
    ),
    ("correlation", "normal"): (
        "Линейная корреляция Пирсона (Pearson r)",
        "SPSS: Analyze -> Correlate -> Bivariate -> Pearson | JASP: Regression -> Correlation -> Pearson",
    ),
    ("correlation", "non_normal"): (
        "Ранговая корреляция Спирмена (Spearman rho / rs)",
        "SPSS: Analyze -> Correlate -> Bivariate -> Spearman | JASP: Regression -> Correlation -> Spearman",
    ),
    ("nominal", "any"): (
        "Критерий хи-квадрат Пирсона (χ²) / точный критерий Фишера",
        "SPSS: Analyze -> Descriptive Statistics -> Crosstabs -> Statistics -> Chi-square | JASP: Frequencies -> Contingency Tables",
    ),
}


def ranks(values: list[float]) -> list[float]:
    indexed = sorted(enumerate(values), key=lambda x: x[1])
    res = [0.0] * len(values)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            res[indexed[k][0]] = avg_rank
        i = j + 1
    return res


def spearman_rho(x: list[float], y: list[float]) -> float:
    if len(x) != len(y) or len(x) < 3:
        raise ValueError("Нужно минимум 3 пары значений одинаковой длины.")
    rx, ry = ranks(x), ranks(y)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return round(num / den, 4) if den else 0.0


def main() -> int:
    print("Матрица выбора статистического критерия (SPSS / JASP / ГОСТ 7.32–2017)")
    print("=" * 72)
    for (design, dist), (name, path) in MATRIX.items():
        print(f"[{design} | {dist}] -> {name}\n  {path}\n")
    print("Пример расчёта ранговой корреляции Спирмена rs([12,15,18,21,25], [30,33,40,42,50]):")
    print("  rs =", spearman_rho([12, 15, 18, 21, 25], [30, 33, 40, 42, 50]))
    print("\nОнлайн-разбор и оформление таблиц SPSS/JASP по ГОСТ: https://akademsalon.ru/statisticheskiy-analiz-dannyh-spss-jasp.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
