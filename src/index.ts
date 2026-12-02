import { callQpuTool, DEFAULT_ENDPOINT, type McpToolReply } from "./mcp-client.ts";

export const REPOSITORY = "qsim";
export const QPU_ENDPOINT = DEFAULT_ENDPOINT;

export { callQpuTool, type McpToolReply };

export async function getQuantumlibEntry() {
  return callQpuTool<{"repositories": Array<{"name": string; "sealed": boolean; "compute": {"origin": string}; "implementedHere": string[]; "tools": string[]}>}>(
    "quantumlib",
    { repository: REPOSITORY, documentation: true },
  );
}

export async function runModelProbe() {
  return callQpuTool("circuit", { qsim: "2\n0 h 0\n1 cnot 0 1\n" });
}
