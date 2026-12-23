# qsim · QPU Adapter

Fast C++ and Python library for state-vector simulation of quantum circuits.

- **Upstream model**: <https://github.com/quantumlib/qsim>
- **Primary language**: C++
- **Computed by**: the upstream `qsimcirq` package, locally (`simulate`: qsim circuit text → amplitudes and probabilities); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with qsimcirq installed)
npm test              # node --test tests/adapter.test.ts
```
