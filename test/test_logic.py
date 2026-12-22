# SPDX-FileCopyrightText: 2026 Yukine Higuchi
# SPDX-License-Identifier: BSD-3-Clause

import unittest
from cmd_vel_watchdog.watchdog_node import slew_limit


class TestSlewLimit(unittest.TestCase):
    def test_accel_clamped(self):
        self.assertAlmostEqual(slew_limit(0.0, 2.0, 0.1), 0.1)

    def test_decel_clamped(self):
        self.assertAlmostEqual(slew_limit(1.0, 0.0, 0.2), 0.8)

    def test_reaches_target_within_limit(self):
        self.assertAlmostEqual(slew_limit(0.9, 1.0, 0.2), 1.0)


if __name__ == '__main__':
    unittest.main()
