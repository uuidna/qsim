import test from "node:test";
import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { quantumlibMetadata, REPOSITORY, runModelProbe, simulate } from "../src/index.ts";

const close = (a: number, b: number) => assert.ok(Math.abs(a - b) < 1e-6, `${a} != ${b}`);

test(`${REPOSITORY} TypeScript adapter computes locally through upstream qsimcirq`, () => {
  assert.equal(quantumlibMetadata().package, "qsimcirq");
  const bell = runModelProbe();
  assert.equal(bell.amplitudes.length, 4);
  close(bell.probabilities["00"], 0.5);
  close(bell.probabilities["11"], 0.5);
  close(simulate("1\n0 h 0\n1 z 0\n2 h 0\n").probabilities["0"], 0);
  assert.throws(() => simulate("2\n0 bogus 0\n"), /unsupported gate/);
});

test(`${REPOSITORY} adapter holds no network client`, () => {
  assert.equal(existsSync(new URL("../src/mcp-client.ts", import.meta.url)), false);
  assert.doesNotMatch(readFileSync(new URL("../src/index.ts", import.meta.url), "utf8"), /fetch\(|https?:\/\//);
});
