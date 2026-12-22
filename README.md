# cim-bit-serial-pe

<!-- BEGIN GENERATED PROJECT GUIDE -->

## Purpose and first steps

Compare bit-serial and parallel INT4 dot products.

**Who it is for:** Hardware learners comparing bit-serial arithmetic and locally stored weights.

**First task:** Predict the two extreme sums before running the models.

**What to expect:** Paired 399-transaction references and a negative-control bench.

**Current scope:** The signed eight-lane models and bench are executable. The learner implements the two datapaths.

**Start here:** [Arithmetic and interface proposal](ARCHITECTURE.md).

**Related projects:** [tiny-tpu-systolic-array](https://github.com/zesun33/tiny-tpu-systolic-array), [neuro-cim-tile](https://github.com/zesun33/neuro-cim-tile).

[Choose another project](https://github.com/zesun33/personal-projects/blob/main/GETTING_STARTED.md).
<!-- END GENERATED PROJECT GUIDE -->

## Signed INT4, one bit plane at a time

A register-backed dot product makes the cost of serialization visible. Read the [arithmetic and timing contract](ARCHITECTURE.md). Predict the largest positive eight-lane result and the minimum signed accumulator width. Then check your reasoning with the [independent multiply and bit-plane models](tests/model.py).

```bash
python3 -B tests/model.py --trace -3 -8
./scripts/verify.sh
```

Python 3.9+ is enough for these 399 cases, including all 256 scalar combinations. The negative controls cover the sign plane, truncation, ignored reuse and reversed lane order.

## Write and check your first implementation

Place [hw-ml-tutorials](https://github.com/zesun33/hw-ml-tutorials) next to this repository for the shared SystemVerilog testbench. Run from this directory using Bash and Podman, or set `CONTAINER_RUNTIME=docker`. For a different checkout path, set `TUTORIALS_DIR` for the first command and adjust the runner path below. Set `CIM_DIR` to this repository's absolute path when calling the runner directly from a non-sibling checkout.

```bash
./scripts/verify.sh --bench
../hw-ml-tutorials/scripts/lab.sh serial --rtl
../hw-ml-tutorials/scripts/lab.sh parallel --rtl
```

`--bench` validates the monitor with a file-driven replay and injected faults, independently of your design. `--rtl` compiles your starter under `rtl/` and fails with `STUDENT_RTL_PENDING` until you replace the marker with your own implementation. Run it again after each change. Inspect the first mismatching transaction in the saved log and waveform under `work/`. The [course instructions](https://github.com/zesun33/hw-ml-tutorials/tree/main/courses/university-asic) explain how to keep manual and agent-assisted experiments separate.

The models and testbench are teaching tools. Your RTL, synthesis, layout and physical measurements remain open.
