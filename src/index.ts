import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "qsim";

const SRC = fileURLToPath(new URL(".", import.meta.url));

export interface Simulation {
  repository: string;
  qubits: number;
  amplitudes: Array<{ re: number; im: number }>;
  probabilities: Record<string, number>;
  qsimcirq: string;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  gates: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "qsim_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function simulate(circuit: string): Simulation {
  return runPython<Simulation>(["simulate", circuit]);
}

export function runModelProbe(): Simulation {
  return simulate("2\n0 h 0\n1 cnot 0 1\n");
}
