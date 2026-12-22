# cim-bit-serial-pe

<!-- BEGIN GENERATED PROJECT GUIDE -->

## Signed INT4 dot products

Compare parallel multiplication with four-cycle bit-plane accumulation for eight signed INT4 lanes.

The output range spans −448 to +512. A signed 10-bit accumulator ends at +511, so the design requires 11 bits.

Each reference model covers 399 transactions, including all 256 scalar pairs. The shared bench checks the interface. Both RTL datapaths remain open.

[Arithmetic and cycle contract](ARCHITECTURE.md)

Run `./scripts/verify.sh` to compare independent arithmetic models and check injected errors.

**Related projects:** [tiny-tpu-systolic-array](https://github.com/zesun33/tiny-tpu-systolic-array), [neuro-cim-tile](https://github.com/zesun33/neuro-cim-tile).

[Choose another project](https://github.com/zesun33/personal-projects/blob/main/GETTING_STARTED.md).
<!-- END GENERATED PROJECT GUIDE -->

## Signed INT4 arithmetic

The [cycle contract](ARCHITECTURE.md) defines one compute edge for the parallel datapath and four for the bit-serial datapath. The [reference models](tests/model.py) compare the full sum of products with signed bit-plane accumulation under weight reuse.

```bash
python3 -B tests/model.py --trace -3 -8
./scripts/verify.sh
```

Python 3.9+ is enough for these 399 cases, including all 256 scalar combinations. The negative controls cover the sign plane, truncation, ignored reuse and reversed lane order.

## Verify the transaction interface

Place [hw-ml-tutorials](https://github.com/zesun33/hw-ml-tutorials) next to this repository for the shared SystemVerilog testbench. Run from this directory using Bash and Podman, or set `CONTAINER_RUNTIME=docker`. For a different checkout path, set `TUTORIALS_DIR` for the first command and adjust the runner path below. Set `CIM_DIR` to this repository's absolute path when calling the runner directly from a non-sibling checkout.

```bash
./scripts/verify.sh --bench
```

The monitor replays known transactions and rejects injected faults. The files in `rtl/` define ports and intentionally stop at `STUDENT_RTL_PENDING` until functional RTL is supplied. The [implementation workflow](https://github.com/zesun33/hw-ml-tutorials/tree/main/courses/university-asic) uses the same vectors for independent implementations.

After implementing the datapath, run the corresponding RTL check and inspect the simulation log and waveform under `work/`.

```bash
../hw-ml-tutorials/scripts/lab.sh serial --rtl
../hw-ml-tutorials/scripts/lab.sh parallel --rtl
```
