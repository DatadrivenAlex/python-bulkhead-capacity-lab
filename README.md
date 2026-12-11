# Python Bulkhead Capacity Lab

Compare shared and per-tenant request concurrency limits on the same workload.

`requests` are synthetic `[arrival_seconds, tenant, duration_seconds]` rows in arrival order; `limit` applies once globally in shared mode and per tenant in isolated mode. Completed slots are released before admitting arrivals at the same time. Full pools reject rather than queue. Reported counts show isolation at the cost of a potentially larger combined concurrency budget; this is not a throughput benchmark or a service implementation.

## Run locally

Python 3.11+; no third-party dependencies.

```sh
python demo.py example.json
python -m unittest discover -v
```

`example.json` contains synthetic input for the demo.
