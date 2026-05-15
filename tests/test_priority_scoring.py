from backend.app.services.priority_scoring import calculate_priority


def test_critical_case_score():
    text = "أسرة نازحة لا يوجد دخل لديها أطفال وسوء تغذية وتحتاج غذاء ودواء"
    score, priority, red_flags, needs = calculate_priority(text)

    assert score >= 80
    assert priority == "Critical"
    assert "Malnutrition risk" in red_flags
    assert "Food basket" in needs


def test_low_case_score():
    text = "طلب مساعدة عام بدون تفاصيل كافية"
    score, priority, red_flags, needs = calculate_priority(text)

    assert score < 35
    assert priority == "Low"
