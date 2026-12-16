# Quant job report: smoke-pass2b-s3-001

- Status: passed
- Started: 2026-12-16T01:07:55Z
- Finished: 2026-12-16T01:08:30Z
- Root: /home/runner/work/ts-rdp/ts-rdp
- Events: self_heal_started, self_heal_succeeded

## hash_check
```json
{
  "spec.json": {
    "ok": true,
    "expected": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c",
    "actual": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c"
  },
  "run_sweep.py": {
    "ok": true,
    "expected": "69cd6fddb03085832ae8419d0a7fe61795b32ebab11285b56e53e2ae99842f49",
    "actual": "69cd6fddb03085832ae8419d0a7fe61795b32ebab11285b56e53e2ae99842f49"
  },
  "verify_assertions.py": {
    "ok": true,
    "expected": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615",
    "actual": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615"
  }
}
```

## sweep
```json
{
  "cmd": [
    "/opt/hostedtoolcache/Python/3.12.16/x64/bin/python",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/run_sweep.py",
    "--spec",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/spec.json",
    "--out",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001"
  ],
  "returncode": 1,
  "timed_out": false,
  "stdout": "",
  "stderr": "Traceback (most recent call last):\n  File \"/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/run_sweep.py\", line 71, in <module>\n    main()\n  File \"/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/run_sweep.py\", line 52, in main\n    ).pl()\n      ^^\nAttributeError: '_duckdb.DuckDBPyConnection' object has no attribute 'pl'\n",
  "started_at_utc": "2026-12-16T01:07:55Z",
  "finished_at_utc": "2026-12-16T01:07:58Z"
}
```

## self_heal
```json
{
  "attempted": true,
  "ok": true,
  "attempt": 1,
  "model": "qwen/qwen4-35b-a3b"
}
```

## post_heal_hash_check
```json
{
  "spec.json": {
    "ok": true,
    "expected": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c",
    "actual": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c"
  },
  "verify_assertions.py": {
    "ok": true,
    "expected": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615",
    "actual": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615"
  }
}
```

## self_heal_sweep
```json
{
  "cmd": [
    "/opt/hostedtoolcache/Python/3.12.16/x64/bin/python",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001/self_heal_scratch/run_sweep.py",
    "--spec",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/spec.json",
    "--out",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001/self_heal_work"
  ],
  "returncode": 0,
  "timed_out": false,
  "stdout": "PASS2B S3 STREAM OK: rows=2028609 mean_spread=19.9945 p95_spread=23.2100\n",
  "stderr": "",
  "started_at_utc": "2026-12-16T01:08:28Z",
  "finished_at_utc": "2026-12-16T01:08:30Z"
}
```

## post_heal_run_hash_check
```json
{
  "spec.json": {
    "ok": true,
    "expected": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c",
    "actual": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c"
  },
  "verify_assertions.py": {
    "ok": true,
    "expected": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615",
    "actual": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615"
  }
}
```

## verification
```json
{
  "cmd": [
    "/opt/hostedtoolcache/Python/3.12.16/x64/bin/python",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/verify_assertions.py",
    "--spec",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/spec.json",
    "--work-dir",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001/self_heal_work",
    "--results",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/completed/smoke-pass2b-s3-001/RESULTS.json"
  ],
  "returncode": 0,
  "timed_out": false,
  "stdout": "PASS2B S3 ASSERTIONS OK (rows=2028609, duckdb=2.0.1, polars=2.2.0)\n",
  "stderr": "",
  "started_at_utc": "2026-12-16T01:08:30Z",
  "finished_at_utc": "2026-12-16T01:08:30Z"
}
```

## verify_output
```json
{
  "job_id": "smoke-pass2b-s3-001",
  "status": "pending_verification",
  "started_at_utc": "2026-12-16T01:07:55Z",
  "root": "/home/runner/work/ts-rdp/ts-rdp",
  "events": [
    "self_heal_started",
    "self_heal_succeeded"
  ],
  "hash_check": {
    "spec.json": {
      "ok": true,
      "expected": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c",
      "actual": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c"
    },
    "run_sweep.py": {
      "ok": true,
      "expected": "69cd6fddb03085832ae8419d0a7fe61795b32ebab11285b56e53e2ae99842f49",
      "actual": "69cd6fddb03085832ae8419d0a7fe61795b32ebab11285b56e53e2ae99842f49"
    },
    "verify_assertions.py": {
      "ok": true,
      "expected": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615",
      "actual": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615"
    }
  },
  "work_dir": "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001",
  "sweep": {
    "cmd": [
      "/opt/hostedtoolcache/Python/3.12.16/x64/bin/python",
      "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/run_sweep.py",
      "--spec",
      "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/spec.json",
      "--out",
      "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001"
    ],
    "returncode": 1,
    "timed_out": false,
    "stdout": "",
    "stderr": "Traceback (most recent call last):\n  File \"/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/run_sweep.py\", line 71, in <module>\n    main()\n  File \"/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/run_sweep.py\", line 52, in main\n    ).pl()\n      ^^\nAttributeError: '_duckdb.DuckDBPyConnection' object has no attribute 'pl'\n",
    "started_at_utc": "2026-12-16T01:07:55Z",
    "finished_at_utc": "2026-12-16T01:07:58Z"
  },
  "self_heal": {
    "attempted": true,
    "ok": true,
    "attempt": 1,
    "model": "qwen/qwen4-35b-a3b"
  },
  "post_heal_hash_check": {
    "spec.json": {
      "ok": true,
      "expected": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c",
      "actual": "26ecf276b6e58d1575f675ced355b1f67fda9e07d37d620cf4380f6dd035310c"
    },
    "verify_assertions.py": {
      "ok": true,
      "expected": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615",
      "actual": "441263cac92add6df91c309cc02718f01fa3035c608f3387fc16a7a18c615615"
    }
  },
  "self_heal_sweep": {
    "cmd": [
      "/opt/hostedtoolcache/Python/3.12.16/x64/bin/python",
      "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001/self_heal_scratch/run_sweep.py",
      "--spec",
      "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/smoke-pass2b-s3-001/spec.json",
      "--out",
      "/home/runner/work/ts-rdp/ts-rdp/jobs/work/smoke-pass2b-s3-001/self_heal_work"
    ],
    "returncode": 0,
    "timed_out": false,
    "stdout": "PASS2B S3 STREAM OK: rows=2028609 mean_spread=19.9945 p95_spread
```