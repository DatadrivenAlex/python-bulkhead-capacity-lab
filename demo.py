'Compare shared and per-tenant request concurrency limits on the same workload.'

from collections import defaultdict
from heapq import heappop, heappush
from math import inf,isfinite


def analyze(data):
    limit = data["limit"]
    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer")
    requests = data["requests"]
    last = -inf
    for arrival, tenant, duration in requests:
        if not isfinite(arrival) or arrival < last or not isinstance(tenant,str) or not tenant:
            raise ValueError("invalid arrival or tenant")
        if not isfinite(duration) or duration <= 0 or not isfinite(arrival + duration):
            raise ValueError("invalid duration")
        last = arrival
    outcome = {}
    for mode in ("shared", "isolated"):
        pools, counts = defaultdict(list), defaultdict(lambda: {"accepted":0,"rejected":0})
        for arrival, tenant, duration in requests:
            heap = pools[None if mode == "shared" else tenant]
            while heap and heap[0] <= arrival:
                heappop(heap)
            if len(heap) == limit:
                counts[tenant]["rejected"] += 1
            else:
                counts[tenant]["accepted"] += 1
                heappush(heap,arrival + duration)
        outcome[mode] = dict(counts)
    return outcome


import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input file")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(analyze(payload), indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
