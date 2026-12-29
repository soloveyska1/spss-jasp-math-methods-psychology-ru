# Математические методы в психологии, педагогике и экономике (SPSS / JASP / Python) + оформление таблиц по ГОСТ 7.32–2017

Открытая шпаргалка и Python-скрипт для студентов-психологов, педагогов, социологов и экономистов, готовящих эмпирическую главу курсовой работы, дипломной (ВКР), магистерской диссертации или научной статьи ВАК/РИНЦ.

- **Разбор расчётов и оформление таблиц SPSS / JASP / R по ГОСТ:** <https://akademsalon.ru/statisticheskiy-analiz-dannyh-spss-jasp.html>
- **Калькулятор валидного процента (Valid Percent) в SPSS при пропусках:** <https://akademsalon.ru/uslugi/64/>
- **8 бесплатных шаблонов Word (`.docx`) по ГОСТ 7.32–2017 (единый архив ZIP):** <https://akademsalon.ru/templates/vse-shablony-gost-2027.zip>
- **Автопроверка готового `.docx` по ГОСТ за 5 секунд в Telegram (`/gost`):** <https://t.me/academic_saloon_bot?start=gh_spss>
- **Гид по ВКР и предзащите для студентов СПбГИПСР:** <https://studkladovaya.ru/vkr>

---

## Быстрая матрица выбора статистического критерия (2027)

| Задача исследования | Проверка нормальности (Шапиро–Уилк) | Критерий | Где найти в JASP / SPSS |
|---|---|---|---|
| **Сравнить 2 независимые группы** (ЭГ vs КГ) | Нормальное (`p > 0,05`, интервальная шкала) | **t-критерий Стьюдента** | `T-Tests → Independent Samples` |
| **Сравнить 2 независимые группы** | Ненормальное или порядковая шкала (опросники) | **U-критерий Манна–Уитни** | `Independent Samples → Mann-Whitney` |
| **Сравнить «до и после» на одной выборке** | Нормальное | **Парный t-критерий Стьюдента** | `T-Tests → Paired Samples` |
| **Сравнить «до и после» на одной выборке** | Ненормальное / малая выборка (`N < 30`) | **T-критерий Уилкоксона** | `Paired Samples → Wilcoxon signed-rank` |
| **Сравнить 3 и более независимых групп** | Нормальное / Ненормальное | **ANOVA / H-критерий Краскела–Уоллиса** | `ANOVA → Kruskal-Wallis` |
| **Найти связь между двумя шкалами** | Нормальное / Порядковая шкала | **Пирсон `r` / Спирмен `rs`** | `Regression → Correlation` |
| **Сравнить частоты / категории** | Номинативная шкала (таблицы сопряжённости) | **Хи-квадрат `χ²` / точный критерий Фишера** | `Frequencies → Contingency Tables` |

---

## 5 правил переноса таблиц из SPSS / JASP в Word по ГОСТ 7.32–2017

1. **Переводите все заголовки столбцов на русский язык:** никаких `Valid Percent`, `Asymp. Sig. (2-tailed)`, `Std. Deviation` внутри основной главы!
2. **Заменяйте десятичную точку на запятую:** в русскоязычном научном тексте пишется `p = 0,014` и `rs = 0,62`, а не `0.014` или `.014`.
3. **Указывайте оба числа — статистику критерия и уровень значимости:** например, *«обнаружены статистически значимые различия по шкале тревожности (U = 142,5; p = 0,018)»*.
4. **Не дублируйте всю таблицу прозой:** в абзаце под таблицей интерпретируются ключевые значимые различия (`p < 0,05` и `p < 0,01`) и связь с гипотезой.
5. **Громоздкие первичные протоколы выносите в Приложения**, оставляя в Главе 2 компактные сводные таблицы (`Таблица 1 — Результаты сравнения показателей...`, 12 пт Times New Roman, одинарный интервал).

---

## Запуск CLI-справочника и расчёта Спирмена

```bash
python3 stat_criteria_selector.py
```

## Полезные бесплатные инструменты
- [Проверка файла `.docx` по ГОСТ 7.32–2017 в браузере](https://akademsalon.ru/proverka-oformleniya-po-gostu.html)
- [Проверка текста на маркеры ИИ](https://akademsalon.ru/proverka-teksta-na-sledy-ii.html)
- [Тренажёр вопросов комиссии ГЭК на защите ВКР](https://akademsalon.ru/trenazher-voprosov-komissii-vkr.html)
- [Онлайн-подбор УДК и шифров ВАК (5.3 / 5.8 / 5.2)](https://akademsalon.ru/podbor-udk-dlya-stati-onlayn.html)
- [ВКР и дипломные по психологии (ориентиры и структура)](https://akademsalon.ru/diplomnaya-po-psihologii.html)

## Лицензия
MIT


> 🎯 **Интерактивный онлайн-подбор критерия SPSS/JASP (бесплатно):** https://akademsalon.ru/vybor-statisticheskogo-kriteriya-spss-jasp.html
> 🧠 **Эмпирическая часть и психологическое исследование для ВКР:** https://akademsalon.ru/psihologicheskoe-issledovanie-dlya-vkr.html

---

## Серия открытых академических справочников 2027 (ГОСТ, ВКР, SPSS, ВАК)

- 📄 [8 чистых шаблонов Word по ГОСТ 7.32–2017 (.docx и .zip)](https://soloveyska1.github.io/gost-7-32-word-templates-2027/) ([GitHub](https://github.com/soloveyska1/gost-7-32-word-templates-2027))
- 📚 [Список литературы по ГОСТ Р 7.0.100–2018: 40+ примеров и конструктор](https://soloveyska1.github.io/spisok-literatury-gost-7-0-100-2018-ru/) ([GitHub](https://github.com/soloveyska1/spisok-literatury-gost-7-0-100-2018-ru))
- 📊 [SPSS и JASP: подбор статистических критериев и матметоды для психологии/ВКР](https://soloveyska1.github.io/spss-jasp-math-methods-psychology-ru/) ([GitHub](https://github.com/soloveyska1/spss-jasp-math-methods-psychology-ru))
- 🎓 [Научная статья ВАК/РИНЦ, подбор УДК и аспирантский реферат (IMRAD 2027)](https://soloveyska1.github.io/vak-rinc-article-structure-udk-2027/) ([GitHub](https://github.com/soloveyska1/vak-rinc-article-structure-udk-2027))
- 🧭 [Оглавление, объект, предмет, цель, задачи и гипотеза курсовой/ВКР (2027)](https://soloveyska1.github.io/vkr-kursovaya-plan-methodology-gost-2027/) ([GitHub](https://github.com/soloveyska1/vkr-kursovaya-plan-methodology-gost-2027))
- 🧰 [Все 25+ бесплатных инструментов для студентов на akademsalon.ru](https://akademsalon.ru/tools.html) · 🤖 [Бесплатная автопроверка `.docx` по ГОСТ в Telegram](https://t.me/academic_saloon_bot?start=gost_check)
