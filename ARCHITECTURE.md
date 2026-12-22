# Stationary-weight INT4 dot product

Compare two digital designs behind the same interface. A packed vector is the unit of work. The serial datapath visits one activation bit position across **all eight lanes** per clock. This supersedes the earlier draft with one externally sequenced activation bit and asynchronous reset.

## Arithmetic to implement

Each lane holds a two's-complement activation and weight in −8…7. The independent checker computes the sum of eight integer products. To derive the serial version, let `s[k]` be the sum of the weights whose activation has bit `k` set.

| Compute edge after acceptance | Contribution |
|---|---|
| 1 | s[0] |
| 2 | 2 × s[1] |
| 3 | 4 × s[2] |
| 4 | −8 × s[3] |

Predict the partial sums for one active lane with activation −3 and weight −8. What breaks if the sign plane adds? Use `tests/model.py` to inspect `bit_planes` after your prediction.

A product ranges from −56 to +64. Across eight lanes the extremes are −448 and +512. Ten signed bits stop at +511. Use **11 signed bits** throughout the accumulator and widen intermediate operands before shifting, negating or summing. A packed slice needs an explicit signed interpretation. Return the exact result. Saturation, rounding and wrap are outside this exercise.

## Cycle contract

Use the ports in [dot_serial](rtl/dot_serial.sv) and [dot_parallel](rtl/dot_parallel.sv). Both use a rising clock and synchronous active-high reset. Reset discards pending work and stored weights. The first request after reset must load weights.

| Port | Meaning |
|---|---|
| `activations[31:0]`, `weights[31:0]` | Lane i occupies bits 4i through 4i+3, lane 0 in bits 3…0 |
| `req_valid`, `req_ready` | Capture a request on a rising edge with both high and reset low. The producer holds inputs and valid until acceptance. |
| `weight_load` | High loads eight new weights and uses them in **this** request. Low reuses the last accepted weights and ignores the weight bus. |
| `resp_valid`, `resp_ready`, `result[10:0]` | A response transfers on a rising edge with both high and reset low. Hold valid and data through any stall. |

Accept only one request at a time. Keep ready low from acceptance through response transfer. The bench allows up to eight idle wait cycles for acceptance. The input buses may change immediately after acceptance. Register the response independently of consumer readiness.

For an acceptance at edge E, the serial response must be visible immediately after E+4, the parallel response after E+1. Transfers occur on the following rising edge at the earliest. The serial version has a fixed four compute edges even when the activation is zero. A zero-skipping extension needs its own latency contract.

## Check before comparing

1. Run `./scripts/verify.sh` to compare the independent sum of products with signed bit planes. The 399 requests cover every scalar pair, lane impulses, permutations, dirty weight buses during reuse, repeated weights and seeded vectors. The suite distinguishes a positive sign plane, ten-bit wrap, incorrect reload and reversed lanes.
2. Draw your state transitions and choose where to latch inputs. Implement the serial version by hand. Check one stalled transaction in the waveform. Change only the sign contribution in a copy and predict which vector will fail first.
3. Implement the parallel comparator by hand with the same capture, storage and output semantics. Record acceptance-to-visible latency, acceptance-to-transfer latency, accepted requests per cycle and actual reuse rate with identical inputs and stalls.
4. Compare synthesis only after both versions pass. Hold library, corner, clock, constraints and workload fixed. Report registers, cell area, slack, and measured switching activity if available. Archive exact inputs and commands. A digital register bank supplies no measured SRAM, analog CIM or energy result.
