import pytest

from legacylift.config import Settings


def test_env_prefix_overrides_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LEGACYLIFT_MAX_ITERATIONS", "3")
    monkeypatch.setenv("LEGACYLIFT_BUDGET_USD", "0.5")

    settings = Settings(_env_file=None)

    assert settings.max_iterations == 3
    assert settings.budget_usd == 0.5
