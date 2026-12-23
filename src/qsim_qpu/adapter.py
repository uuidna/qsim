"""qsim-format circuits simulated locally with the upstream qsimcirq package."""

from __future__ import annotations

from importlib.metadata import version
from typing import Any

REPOSITORY = "qsim"
UPSTREAM = "https://github.com/quantumlib/qsim"


def _gates() -> dict[str, tuple[int, int, Any]]:
    """qsim text gate name -> (qubits, parameters, cirq gate factory), per qsim lib/circuit_qsim_parser.h."""
    import cirq

    return {
        "id1": (1, 0, lambda: cirq.I),
        "h": (1, 0, lambda: cirq.H),
        "t": (1, 0, lambda: cirq.T),
        "x": (1, 0, lambda: cirq.X),
        "y": (1, 0, lambda: cirq.Y),
        "z": (1, 0, lambda: cirq.Z),
        "s": (1, 0, lambda: cirq.S),
        "rx": (1, 1, cirq.rx),
        "ry": (1, 1, cirq.ry),
        "rz": (1, 1, cirq.rz),
        "id2": (2, 0, lambda: cirq.IdentityGate(2)),
        "cz": (2, 0, lambda: cirq.CZ),
        "cnot": (2, 0, lambda: cirq.CNOT),
        "cx": (2, 0, lambda: cirq.CNOT),
        "sw": (2, 0, lambda: cirq.SWAP),
        "is": (2, 0, lambda: cirq.ISWAP),
    }


def gate_names() -> list[str]:
    return sorted(_gates())


def parse(text: str) -> tuple[int, Any]:
    """Parse qsim circuit text ("<qubits>" then "<time> <gate> <qubit...> <param...>" lines) into a cirq circuit."""
    import cirq

    gates = _gates()
    lines = [line.split() for line in text.splitlines() if line.strip() and not line.startswith("#")]
    if not lines or len(lines[0]) != 1 or not lines[0][0].isdigit() or int(lines[0][0]) < 1:
        raise ValueError("first line must be the number of qubits (at least 1)")
    n = int(lines[0][0])
    qubits = cirq.LineQubit.range(n)
    circuit = cirq.Circuit()
    for k, fields in enumerate(lines[1:], start=2):
        if len(fields) < 2 or fields[1] not in gates:
            raise ValueError(f"unsupported gate in line {k}: {' '.join(fields)}")
        arity, nparams, factory = gates[fields[1]]
        args = fields[2:]
        if len(args) != arity + nparams:
            raise ValueError(f"gate {fields[1]} takes {arity} qubits and {nparams} parameters (line {k})")
        targets = [int(a) for a in args[:arity]]
        if any(q < 0 or q >= n for q in targets) or len(set(targets)) != arity:
            raise ValueError(f"qubit out of range in line {k}: {' '.join(fields)}")
        gate = factory(*(float(a) for a in args[arity:]))
        circuit.append(gate.on(*(qubits[q] for q in targets)))
    return n, circuit


def simulate(text: str) -> dict[str, Any]:
    import cirq
    import qsimcirq

    n, circuit = parse(text)
    state = qsimcirq.QSimSimulator().simulate(circuit, qubit_order=cirq.LineQubit.range(n)).final_state_vector
    return {
        "repository": REPOSITORY,
        "qubits": n,
        "amplitudes": [{"re": float(a.real), "im": float(a.imag)} for a in state],
        "probabilities": {format(i, f"0{n}b"): float(abs(a) ** 2) for i, a in enumerate(state)},
        "qsimcirq": version("qsimcirq"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "qsimcirq",
        "version": version("qsimcirq"),
        "gates": gate_names(),
    }
