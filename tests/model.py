"""Independent dot-product and bit-plane models for eight signed INT4 lanes."""
import argparse
from itertools import product
from pathlib import Path
from random import Random

LANES = 8
INT4 = range(-8, 8)
ZERO = (0,) * LANES


def validate(vector):
    if len(vector) != LANES or any(type(x) is not int or x not in INT4 for x in vector):
        raise ValueError("expected eight signed INT4 values")


def pack(vector):
    validate(vector)
    return sum((x & 15) << (4 * lane) for lane, x in enumerate(vector))


def parallel(activations, weights):
    validate(activations)
    validate(weights)
    return sum(a * w for a, w in zip(activations, weights))


def bit_planes(activations, weights):
    """Four signed contributions in execution order, before accumulation."""
    validate(activations)
    validate(weights)
    planes = []
    for bit, scale in enumerate((1, 2, 4, -8)):
        selected = sum(w for a, w in zip(activations, weights) if a & (1 << bit))
        planes.append(selected * scale)
    return planes


def cases():
    # (activations, load_new_weights, weight_bus). An ignored bus is deliberately dirty.
    yield (-8,) * LANES, True, (-8,) * LANES
    yield (7,) * LANES, False, (7,) * LANES
    yield (-8,) * LANES, True, (7,) * LANES
    yield ZERO, False, (-8,) * LANES
    yield (-1,) * LANES, True, (1,) * LANES
    yield (1,) * LANES, False, ZERO
    yield tuple(range(-4, 4)), True, tuple(range(7, -1, -1))
    for a, w in product(INT4, repeat=2):
        yield (a,) + ZERO[1:], True, (w,) + ZERO[1:]
    for lane in range(LANES):
        impulse = tuple(int(i == lane) for i in range(LANES))
        yield impulse, True, tuple(range(-8, 0))
    rng = Random(151)
    for index in range(128):
        activations = tuple(rng.choice(INT4) for _ in range(LANES))
        bus = tuple(rng.choice(INT4) for _ in range(LANES))
        yield activations, index % 4 == 0, bus


def check(latency):
    if not __debug__:
        raise SystemExit("run with Python assertions enabled")
    assert pack(tuple(range(-4, 4))) == 0x3210fedc
    for bad in (ZERO[1:], (8,) * LANES, (-9,) * LANES, (True,) * LANES):
        try:
            parallel(ZERO, bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid input accepted {bad}")
    stored = ZERO
    extrema = set()
    killed = set()
    vectors = []
    for activations, load, bus in cases():
        if load:
            stored = bus
        answer = parallel(activations, stored)
        parts = bit_planes(activations, stored)
        assert sum(parts) == answer and -448 <= answer <= 512
        assert all(-1024 <= sum(parts[:i]) <= 1023 for i in range(1, 5))
        extrema.add(answer)
        mutants = {
            "positive sign bit": sum(parts[:-1]) - parts[-1],
            "ten-bit wrap": ((answer + 512) % 1024) - 512,
            "ignore reuse": parallel(activations, bus),
            "reversed weights": parallel(activations, stored[::-1]),
        }
        killed.update(name for name, value in mutants.items() if value != answer)
        request = (int(load) << 64) | (pack(bus) << 32) | pack(activations)
        vectors.append(f"{request:x} {answer & 0x7ff:x} {latency} {latency}")
    assert {-448, 512} <= extrema and len(killed) == 4
    print(f"PASS INT4 serial and parallel models, {len(vectors)} cases including "
          "256 scalar pairs, eight-lane extrema -448 and +512, four mutations detected")
    return vectors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--variant", choices=["serial", "parallel"], default="serial")
    parser.add_argument("--vectors", type=Path)
    parser.add_argument("--trace", nargs=2, type=int, metavar=("ACTIVATION", "WEIGHT"))
    args = parser.parse_args()
    if args.trace:
        a, w = args.trace
        terms = bit_planes((a,) + ZERO[1:], (w,) + ZERO[1:])
        for index, term in enumerate(terms):
            print(f"bit={index} contribution={term} accumulator={sum(terms[:index + 1])}")
        raise SystemExit(0)
    rows = check(4 if args.variant == "serial" else 1)
    if args.vectors:
        args.vectors.write_text("\n".join(rows) + "\n")
