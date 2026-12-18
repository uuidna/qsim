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
  assert(probe.data_json.find("0.7071067811865476") != std::string::npos);

  auto echo = qpu_adapter::call_qpu_tool("echo", "{\"forward\":[{\"gate\":\"H\",\"qubits\":[{\"kind\":\"line\",\"x\":0}]}],\"perturbation\":{\"gate\":\"Z\",\"qubits\":[{\"kind\":\"line\",\"x\":0}]}}");
  assert(echo.http_status == 200);
  assert(echo.data_json.find("\"probability\":0") != std::string::npos);

  auto qft = qpu_adapter::call_qpu_tool("algorithm", "{\"name\":\"qft\"}");
  assert(qft.http_status == 200);
  assert(qft.data_json.find("\"name\":\"qft\"") != std::string::npos);

  auto stmt = qpu_adapter::call_qpu_tool("statements", "{\"topic\":\"qsim\"}");
  assert(stmt.http_status == 200);
  assert(stmt.data_json.find("qsim is a fast") != std::string::npos);

  std::cout << "qsim C++ adapter full checks passed (" << qpu_adapter::kAdapterVersion << ")\n";
  return 0;
}
