from backend.app.services.fallback_analyzer import analyze_with_rules


def test_fallback_extracts_family_and_location():
    text = "الاسم: أم محمد\nالمدينة: تعز\nعدد أفراد الأسرة: 7\nلا يوجد دخل وتحتاج غذاء"
    result = analyze_with_rules(text)

    assert result.applicant_name == "أم محمد"
    assert result.location == "تعز"
    assert result.family_size == 7
    assert result.risk_score > 0
