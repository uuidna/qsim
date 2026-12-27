# qsim · QPU Adapter

Fast C++ and Python library for state-vector simulation of quantum circuits.

- **Upstream model**: <https://github.com/quantumlib/qsim>
- **Primary language**: C++
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `circuit`, `algorithm`, `echo`
- **QPU register address**: `9ce14b20-1c06-6d22-ac77-c0d5187d24ad`

## Test

```bash
npm run test:native   # make test
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## QPU capacity

The QPU register's capacity, read live and multiplied out level by level (122 qubits in one UUID, 32 in a handle, 2^32 handles): see [QPU-CAPACITY.md](QPU-CAPACITY.md) and `node qpu-capacity.mjs`.
