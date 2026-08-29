#!/usr/bin/env python3
"""Recovered B1/B2/B3 reconciliation from the benchmark log and model spec."""

from __future__ import annotations

import csv
from pathlib import Path


def load_rows(path: str):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    rows = load_rows(str(Path(__file__).resolve().parent.parent / 'bench' / 'bench_log.csv'))
    model_params = 4.2e9
    bytes_per_param = 2
    weight_mem_gb = model_params * bytes_per_param / (1024**3)  # GiB-style for model bytes
    # The assignment explicitly states decimal GB: 4.2B * 2 = 8.4 GB decimal.
    print('Model weight memory (decimal GB):', 4.2e9 * 2 / 1e9)
    gpu_mem = 24.0
    usable_mem = gpu_mem * 0.92
    non_kv = 1.6
    remaining = usable_mem - (4.2e9 * 2 / 1e9) - non_kv
    print('Usable GPU memory (GB):', usable_mem)
    print('Remaining KV headroom (GB):', remaining)
    kv_bytes_per_layer_token = 8 * 128 * 2 * 2
    kv_bytes_per_token = kv_bytes_per_layer_token * 28
    print('KV bytes/token:', kv_bytes_per_token)
    print('KV bytes/token for 4096 tokens:', kv_bytes_per_token * 4096)
    print('KV bytes/token in GB decimal:', (kv_bytes_per_token * 4096) / 1e9)
    print('KV bytes/token in GiB:', (kv_bytes_per_token * 4096) / (1024**3))

    # compare predicted concurrency
    print('Predicted concurrency ~', remaining / ((kv_bytes_per_token * 4096) / 1e9))

    # print rows of interest
    print('\nRelevant CSV rows:')
    for row in rows:
        if row['prompt_len'] in {'3584', '512'}:
            print(row)

    # derived B3 numbers from the target row
    row = rows[20]
    total_tokens = 24 * (3584 + 512)
    generated_tokens = 24 * 512
    reported_tok_s = float(row['reported_tok_s'])
    print('\nBatch 24 long prompt row:')
    print('total_tokens', total_tokens)
    print('generated_tokens', generated_tokens)
    print('reported token/s', reported_tok_s)
    print('derived reported_tok_s from total tokens', total_tokens / 61.16)
    print('generated tokens/s', generated_tokens / 61.16)


if __name__ == '__main__':
    main()
