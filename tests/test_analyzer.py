import pytest

from app.analyzer import analyze_password


def test_weak_password():
    result = analyze_password("password123")
    assert result["score"] == 0


def test_strong_password():
    result = analyze_password("x7!Qm2#Lp9@Vz5")
    assert result["score"] == 4


def test_empty_password():
    with pytest.raises(ValueError):
        analyze_password("")


def test_long_password():
    with pytest.raises(ValueError):
        analyze_password("a" * 73)


def test_result_structure():
    result = analyze_password("password123")
    assert set(result.keys()) == {
        "score",
        "strength",
        "crack_times",
        "warning",
        "suggestions",
    }


def test_password_privacy():
    result = analyze_password("x7!Qm2#Lp9@Vz5")
    assert "x7!Qm2#Lp9@Vz5" not in str(result)