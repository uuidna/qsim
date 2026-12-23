import importlib.util
import unittest

from qsim_qpu import quantumlib_metadata, simulate

BELL = "2\n0 h 0\n1 cnot 0 1\n"


class QsimAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "qsim")
        self.assertEqual(meta["package"], "qsimcirq")
        self.assertIn("cnot", meta["gates"])

    def test_bell_state_probabilities(self) -> None:
        r = simulate(BELL)
        self.assertEqual(r["qubits"], 2)
        self.assertEqual(len(r["amplitudes"]), 4)
        p = r["probabilities"]
        self.assertAlmostEqual(p["00"], 0.5, places=6)
        self.assertAlmostEqual(p["11"], 0.5, places=6)
        self.assertAlmostEqual(p["01"], 0.0, places=6)
        self.assertAlmostEqual(p["10"], 0.0, places=6)
        self.assertAlmostEqual(r["amplitudes"][0]["re"], 0.5 ** 0.5, places=6)

    def test_echo_h_z_h_leaves_no_return_probability(self) -> None:
        p = simulate("1\n0 h 0\n1 z 0\n2 h 0\n")["probabilities"]
        self.assertAlmostEqual(p["0"], 0.0, places=6)
        self.assertAlmostEqual(p["1"], 1.0, places=6)

    def test_idle_qubits_stay_in_register(self) -> None:
        r = simulate("3\n0 x 2\n")
        self.assertEqual(len(r["amplitudes"]), 8)
        self.assertAlmostEqual(r["probabilities"]["001"], 1.0, places=6)

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            simulate("2\n0 h 5\n")
        with self.assertRaises(ValueError):
            simulate("2\n0 bogus 0\n")
        with self.assertRaises(ValueError):
            simulate("")

    def test_no_network_client_remains(self) -> None:
        self.assertIsNone(importlib.util.find_spec("qsim_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
