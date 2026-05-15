from dataclasses import dataclass


@dataclass(frozen=True)
class ScoringRule:
    keywords: tuple[str, ...]
    score: int
    red_flag: str
    need: str | None = None


RULES = [
    ScoringRule(("سوء تغذية", "malnutrition", "هزال"), 25, "Malnutrition risk", "Medical support"),
    ScoringRule(("نازح", "نزوح", "displaced", "idp"), 15, "Displacement", "Shelter or emergency support"),
    ScoringRule(("لا يوجد دخل", "بدون دخل", "no income", "unemployed"), 15, "No income", "Cash assistance"),
    ScoringRule(("طفل", "أطفال", "children", "child"), 10, "Children in household", None),
    ScoringRule(("مرض مزمن", "سكري", "سرطان", "فشل كلوي", "chronic", "cancer"), 20, "Medical vulnerability", "Medical support"),
    ScoringRule(("إعاقة", "معاق", "disability", "disabled"), 20, "Disability", "Specialized support"),
    ScoringRule(("أرملة", "يتيم", "orphan", "widow"), 15, "Protection vulnerability", "Protection support"),
    ScoringRule(("إيجار", "rent", "متأخر"), 10, "Rent or shelter pressure", "Rent support"),
    ScoringRule(("غذاء", "طعام", "food", "جوع"), 15, "Food insecurity", "Food basket"),
    ScoringRule(("دواء", "علاج", "عملية", "medicine", "treatment", "surgery"), 15, "Health support needed", "Medical support"),
    ScoringRule(("ماء", "water", "صرف صحي", "sanitation"), 10, "WASH need", "Water and sanitation support"),
]


def calculate_priority(text: str) -> tuple[int, str, list[str], list[str]]:
    normalized = text.lower()
    score = 0
    red_flags: list[str] = []
    needs: list[str] = []

    for rule in RULES:
        if any(keyword.lower() in normalized for keyword in rule.keywords):
            score += rule.score
            if rule.red_flag not in red_flags:
                red_flags.append(rule.red_flag)
            if rule.need and rule.need not in needs:
                needs.append(rule.need)

    score = min(score, 100)

    if score >= 80:
        priority = "Critical"
    elif score >= 60:
        priority = "High"
    elif score >= 35:
        priority = "Medium"
    else:
        priority = "Low"

    return score, priority, red_flags, needs
