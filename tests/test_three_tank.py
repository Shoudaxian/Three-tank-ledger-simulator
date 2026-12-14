import unittest
from src.three_tank import simulate, signed_orifice_flow


class ThreeTankTests(unittest.TestCase):
    def test_empty_system_pumps_off_stays_empty(self):
        r = simulate({"initial_levels": [0, 0, 0], "pump_flow_1": 0, "pump_flow_3": 0, "duration": 2})
        self.assertEqual(r["final_levels"], [0, 0, 0])

    def test_equal_levels_have_zero_link_flow(self):
        self.assertEqual(signed_orifice_flow(.4, .4, 1e-4, .62), 0)

    def test_flow_direction_changes_sign(self):
        self.assertGreater(signed_orifice_flow(.5, .2, 1e-4, .62), 0)
        self.assertLess(signed_orifice_flow(.2, .5, 1e-4, .62), 0)

    def test_internal_transfer_conserves_total_volume(self):
        r = simulate({"initial_levels": [.8, .2, .1], "pump_flow_1": 0, "pump_flow_3": 0,
                      "outlet_area_1": 0, "outlet_area_2": 0, "outlet_area_3": 0, "duration": 5})
        self.assertAlmostEqual(r["summary"]["initial_volume_l"], r["summary"]["final_volume_l"], places=9)

    def test_global_mass_balance_with_pumps_outlets(self):
        r = simulate({"duration": 30})
        self.assertLess(abs(r["summary"]["mass_balance_residual_m3"]), 1e-10)

    def test_bounds_and_overflow_are_accounted(self):
        r = simulate({"initial_levels": [1.19, 1.19, 1.19], "pump_flow_1": .01, "pump_flow_3": .01,
                      "duration": 5, "dt": .05})
        self.assertTrue(all(0 <= h <= 1.2 for h in r["final_levels"]))
        self.assertGreater(r["summary"]["overflow_l"], 0)

    def test_downstream_outflow_uses_limited_upstream_inflow(self):
        r = simulate({"tank_area": .01, "initial_levels": [.001, .001, .001], "pump_flow_1": 0,
                      "pump_flow_3": 0, "connection_area_12": .01, "connection_area_23": .01,
                      "outlet_area_1": 0, "outlet_area_2": .01, "outlet_area_3": 0,
                      "duration": .1, "dt": .1})
        self.assertGreaterEqual(min(r["final_levels"]), 0)
        self.assertLess(abs(r["summary"]["mass_balance_residual_m3"]), 1e-10)

    def test_smaller_time_step_is_stable(self):
        a = simulate({"duration": 10, "dt": .1})
        b = simulate({"duration": 10, "dt": .05})
        self.assertLess(max(abs(x-y) for x, y in zip(a["final_levels"], b["final_levels"])), .02)

    def test_invalid_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate({"dt": 0})


if __name__ == "__main__":
    unittest.main()
