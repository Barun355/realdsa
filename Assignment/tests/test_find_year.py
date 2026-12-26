import os
from pathlib import Path

import pytest

from binary_search import find_year

REPO_DIR = Path(__file__).resolve().parents[2]


@pytest.fixture(autouse=True)
def run_from_repo_root():
    os.chdir(REPO_DIR)


class TestKnownSamples:
    def test_early_year_sample(self):
        assert find_year(17275) == 1003

    def test_mid_year_sample(self):
        assert find_year(25070108) == 5166

    def test_late_year_sample(self):
        assert find_year(48595663) == 9084


class TestRangeBounds:
    def test_first_year_first_month(self):
        assert find_year(329) == 1000

    def test_incomplete_last_year_first_month(self):
        assert find_year(50113385) == 9333

    def test_incomplete_last_year_last_existing_month(self):
        assert find_year(50114113) == 9333


class TestMonthTransitions:
    def test_first_year_next_month(self):
        assert find_year(1017) == 1000

    def test_year_boundary_next_january(self):
        assert find_year(5403) == 1001


class TestStaleMidAndIncompleteYear:
    def test_last_complete_year_june(self):
        assert find_year(50110431) == 9332

    def test_last_complete_year_december(self):
        assert find_year(50113355) == 9332


class TestMissingValues:
    def test_below_global_minimum(self):
        assert find_year(328) == -1

    def test_gap_between_consecutive_months(self):
        assert find_year(330) == -1

    def test_above_global_maximum(self):
        assert find_year(50114114) == -1

    def test_zero(self):
        assert find_year(0) == -1

    def test_negative(self):
        assert find_year(-1) == -1
