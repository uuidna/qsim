import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  assert.ok(tools.some((t) => t.name === "circuit") && tools.some((t) => t.name === "algorithm") && tools.some((t) => t.name === "echo"));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal((probe.structuredContent.amplitudes as unknown[]).length, 4);

  const echo = await callQpuTool("echo", { forward: [{ gate: "H", qubits: [{ kind: "line", x: 0 }] }], perturbation: { gate: "Z", qubits: [{ kind: "line", x: 0 }] } });
  assertProofReceipt(echo);
  assert.equal(echo.structuredContent.probability, 0);

  const qft = await callQpuTool("algorithm", { name: "qft" });
  assertProofReceipt(qft);
  assert.equal(qft.structuredContent.name, "qft");

  await callQpuToolExpectError("circuit", { qasm: "BAD" });
});
