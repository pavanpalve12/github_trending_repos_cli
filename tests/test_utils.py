import trending_repos_cli.utils as utils
import trending_repos_cli.tabulate_data as tabulate
from datetime import date, datetime, timedelta
from dateutil.relativedelta import relativedelta
from tests.conftest import FakeDate
import pytest

@pytest.fixture
def freeze_today(monkeypatch):
    """
    Usage:
        freeze_today(2025, 12, 2)
    Makes utils.date.today() return the given fake date.
    """
    from trending_repos_cli import utils  # import inside fixture (safe for test collection)

    def _freeze(y, m, d):
        FakeDate._today = FakeDate(y, m, d)
        monkeypatch.setattr(utils, "date", FakeDate)

    return _freeze

def test_compute_duration(freeze_today):
    freeze_today(2025, 12, 2)
    
    assert utils.compute_duration("day") == FakeDate(2025, 12, 1), "duration for day is incorrect"
    assert utils.compute_duration("week") == FakeDate(2025, 11, 25), "duration for day is incorrect"
    assert utils.compute_duration("month") == FakeDate(2025, 11, 2), "duration for day is incorrect"
    assert utils.compute_duration("year") == FakeDate(2024, 12, 2), "duration for day is incorrect"
