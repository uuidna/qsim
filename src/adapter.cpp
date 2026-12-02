#include "qpu_adapter.hpp"

namespace qpu_adapter {

McpReply quantumlib_metadata(const std::string& repository) {
  return call_qpu_tool("quantumlib", "{\"repository\":\"" + repository + "\",\"documentation\":true}");
}

McpReply run_model_probe() {
  return call_qpu_tool("circuit", "{\"qsim\":\"2\\n0 h 0\\n1 cnot 0 1\\n\"}");
}

}  // namespace qpu_adapter
