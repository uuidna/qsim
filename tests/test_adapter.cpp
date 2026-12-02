#include "qpu_adapter.hpp"

#include <cassert>
#include <iostream>

int main() {
  auto meta = qpu_adapter::quantumlib_metadata("qsim");
  assert(meta.http_status == 200);
  assert(meta.data_json.find("\"name\":\"qsim\"") != std::string::npos);
  assert(meta.data_json.find("\"sealed\":true") != std::string::npos);

  auto probe = qpu_adapter::run_model_probe();
  assert(probe.http_status == 200);
  assert(probe.data_json.find("\"qubits\":[\"line:0\",\"line:1\"]") != std::string::npos);
  assert(probe.data_json.find("0.7071067811865476") != std::string::npos);

  auto stmt = qpu_adapter::call_qpu_tool("statements", "{\"topic\":\"qsim\"}");
  assert(stmt.http_status == 200);
  assert(stmt.data_json.find("qsim is a fast") != std::string::npos);

  std::cout << "qsim C++ adapter live checks passed against qpu.uuidna.com\n";
  return 0;
}
