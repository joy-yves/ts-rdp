# Quant job report: v2-sync-reaudit-001-beta

- Status: passed
- Started: 2026-12-16T10:21:48Z
- Finished: 2026-12-16T10:34:40Z
- Root: /home/runner/work/ts-rdp/ts-rdp

## hash_check
```json
{
  "spec.json": {
    "ok": true,
    "expected": "2d5847d6b4b497d7bad5a34e39aa444d9ec7a190e8ae47ee292c853ac08ee610",
    "actual": "2d5847d6b4b497d7bad5a34e39aa444d9ec7a190e8ae47ee292c853ac08ee610"
  },
  "run_sweep.py": {
    "ok": true,
    "expected": "233e928aa5c0308f40d95937f8866db1b669924ae8b250b87bfb003f4f82208c",
    "actual": "233e928aa5c0308f40d95937f8866db1b669924ae8b250b87bfb003f4f82208c"
  },
  "verify_assertions.py": {
    "ok": true,
    "expected": "a5539055537cd8fdace68ebcff0ddfdacc89bb77d55f9f680080296d387278ab",
    "actual": "a5539055537cd8fdace68ebcff0ddfdacc89bb77d55f9f680080296d387278ab"
  }
}
```

## sweep
```json
{
  "cmd": [
    "/opt/hostedtoolcache/Python/3.12.16/x64/bin/python",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py",
    "--spec",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/spec.json",
    "--out",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/work/v2-sync-reaudit-001-beta"
  ],
  "returncode": 0,
  "timed_out": false,
  "stdout": "{\"errors\": [], \"parity\": true}\n",
  "stderr": "ill be removed in a future version. Use the 'suffixes' keyword instead.\n  g = up[[\"notional\", \"depth\"]].join(dn[[\"notional\", \"depth\"]], rsuffix=\"_b\", how=\"inner\").sort_index()\n/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py:673: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.\n  g = up[[\"notional\", \"depth\"]].join(dn[[\"notional\", \"depth\"]], rsuffix=\"_b\", how=\"inner\").sort_index()\n/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py:673: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.\n  g = up[[\"notional\", \"depth\"]].join(dn[[\"notional\", \"depth\"]], rsuffix=\"_b\", how=\"inner\").sort_index()\n/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py:673: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.\n  g = up[[\"notional\", \"depth\"]].join(dn[[\"notional\", \"depth\"]], rsuffix=\"_b\", how=\"inner\").sort_index()\n/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py:673: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.\n  g = up[[\"notional\", \"depth\"]].join(dn[[\"notional\", \"depth\"]], rsuffix=\"_b\", how=\"inner\").sort_index()\n/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py:673: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.\n  g = up[[\"notional\", \"depth\"]].join(dn[[\"notional\", \"depth\"]], rsuffix=\"_b\", how=\"inner\").sort_index()\n/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py:673: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.\n  g = up[[\"notional\", \"depth\"]].join(dn[[\"notional\", \"depth\"]], rsuffix=\"_b\", how=\"inner\").sort_index()\n/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/run_sweep.py:673: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in Da
```

## verification
```json
{
  "cmd": [
    "/opt/hostedtoolcache/Python/3.12.16/x64/bin/python",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/verify_assertions.py",
    "--spec",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/queued/v2-sync-reaudit-001-beta/spec.json",
    "--work-dir",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/work/v2-sync-reaudit-001-beta",
    "--results",
    "/home/runner/work/ts-rdp/ts-rdp/jobs/completed/v2-sync-reaudit-001-beta/RESULTS.json"
  ],
  "returncode": 0,
  "timed_out": false,
  "stdout": "ASSERTIONS OK\n",
  "stderr": "",
  "started_at_utc": "2026-12-16T10:34:40Z",
  "finished_at_utc": "2026-12-16T10:34:40Z"
}
```

## verify_output
```json
{
  "assertions": {
    "spec_sha256_echoed": true,
    "script_is_dispatched_version": true,
    "parity_all_pass": true,
    "truncation_test": true,
    "no_feature_timestamp_after_T": true,
    "no_errors": true,
    "all_experiments_present": true,
    "placebo_ci_contains_zero": true,
    "full_sample": true,
    "compact": true
  },
  "audit": {
    "script_sha256": "233e928aa5c0308f40d95937f8866db1b669924ae8b250b87bfb003f4f82208c",
    "errors": {},
    "job_id": "v2-sync-reaudit-001-beta",
    "spec_sha256": "2d5847d6b4b497d7bad5a34e39aa444d9ec7a190e8ae47ee292c853ac08ee610",
    "fleet": "beta",
    "experiments": "E4 E7 E8 M1 PLACEBO",
    "smoke": null,
    "calendar_events": 445,
    "conventions": [
      "bp net of fees; n_sync counts every sync bar and unfilled legs earn 0 (spec.stats)",
      "CIs: 10000-draw UTC-day cluster bootstrap; K1 and K6 use the one-sided lower 95% (alpha_one_sided 0.05)",
      "F1 is evaluated only on F0-filled legs (spec.data.aggTrades_scope), $10k per leg",
      "Holm inputs use F1: oos_a+oos_b for E2/E3/E5/E6 (paired delta) and E7; sealed_x for E8",
      "24 h after each split boundary is embargoed; expanding medians use strictly earlier events",
      "unscheduled 2020 FOMC actions are never used"
    ],
    "results": {
      "parity": {
        "pass": true,
        "rows": [
          "sync_2020|83|83|PASS",
          "sync_2021|118|118|PASS",
          "sync_2022|84|84|PASS",
          "sync_2023|57|57|PASS",
          "sync_2024|49|49|PASS",
          "sync_2025|47|47|PASS",
          "sync_2026|27|27|PASS",
          "solo_2020|229|229|PASS",
          "solo_2021|290|290|PASS",
          "solo_2022|164|164|PASS",
          "solo_2023|110|110|PASS",
          "solo_2024|80|80|PASS",
          "solo_2025|60|60|PASS",
          "solo_2026|39|39|PASS",
          "sync_2022_F0_filled_events|57|57|PASS",
          "sync_2022_F0_mean_net_bp|-15.9+-0.5|-15.924|PASS",
          "macro_2022_0830ET_sync_events|6|6|PASS"
        ]
      },
      "truncation_test": {
        "events": 40,
        "max_abs_z_diff": 9.6e-12,
        "pass": true
      },
      "E4": {
        "status": "exploratory",
        "qc_fail_share": 0.423,
        "abort_limit": 0.4,
        "events": 182,
        "aborted": true
      },
      "E7": {
        "oos_ab_net": "F1|214|-34.9|-62.0|-10.2|-57.5|0.9945",
        "fill_overstatement": "0.014",
        "legs_without_funding_data": 28
      },
      "E8": {
        "sealed_x_net": "F1|240|45.7|27.1|65.7|29.8|0.0001",
        "fill_overstatement": "0.011",
        "min_mean_bp": 30,
        "mean_ok": true
      },
      "M1": {
        "cols": "split|fill|n|mean|ci_lo|ci_hi|lo95_1s|p|n_filled|perp_leg_closure_pct|basis_closure_pct|n_gap|n_weekend",
        "rows": [
          "dev|F0|248|-0.4|-12.8|10.5|-10.7|0.5410|117|61.7|39.4|96|16",
          "dev|F1|248|-1.4|-13.6|9.4|-11.6|0.5981|114|61.7|39.4|96|16",
          "test|F0|142|-1.0|-8.0|6.2|-6.8|0.6129|53|154.1|85.0|66|1
```