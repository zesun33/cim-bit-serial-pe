# cim-bit-serial-pe

<!-- BEGIN GENERATED PROJECT GUIDE -->

## Purpose and first steps

Specify a proposed bit-serial compute-in-memory processing element.

**Who it is for:** Hardware learners comparing bit-serial arithmetic and locally stored weights.

**First task:** Work through the activation-bit accumulation equation and the proposed interface.

**What to expect:** An architectural specification to guide a future RTL implementation and reference model.

**Current scope:** Architecture draft only: no RTL, simulation tests, measured area, or power results are present.

**Start here:** [Arithmetic and interface proposal](ARCHITECTURE.md).

**Related projects:** [tiny-tpu-systolic-array](https://github.com/zesun33/tiny-tpu-systolic-array), [neuro-cim-tile](https://github.com/zesun33/neuro-cim-tile).

[Choose another project](https://github.com/zesun33/personal-projects/blob/main/GETTING_STARTED.md).
<!-- END GENERATED PROJECT GUIDE -->

Architecture proposal for a digital compute-in-memory processing element using locally stored weights and bit-serial activations.

## Current implementation

This repository currently contains this README and [ARCHITECTURE.md](ARCHITECTURE.md). The proposed processing element has no RTL or executable regression yet.

## Why study this design?

Bit-serial arithmetic trades extra cycles for a smaller arithmetic datapath. Keeping weights near the accumulator can reduce repeated weight movement. The architecture document specifies a first INT4 weight interface and the per-bit accumulation equation.

## Proposed features

- A stationary weight register and serial activation slices.
- Accumulation across bit positions, with signed arithmetic and saturation behavior to specify and check.
- Zero skipping to avoid work for inactive activation bits. Its area, power, and performance benefit has not been measured here.

## Next concrete milestone

Implement the documented interface in a small RTL block, create a software arithmetic reference, and compare signed inputs, zero cases, and accumulator boundaries. Wider precision modes need explicit interface and arithmetic decisions before they can be claimed as supported.
