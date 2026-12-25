# Copyright 2026 Yohei Sato
# SPDX-License-Identifier: BSD-3-Clause
import pytest


@pytest.mark.parametrize('work_sec,break_sec', [(1, 1), (2, 1)])
def test_timer_intervals_valid(work_sec, break_sec):
    """Verify that work and break intervals are positive."""
    assert work_sec > 0
    assert break_sec > 0
