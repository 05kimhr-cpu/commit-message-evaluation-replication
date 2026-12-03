"""Recompute primary-judge point estimates from nine aggregate counts, without item labels.

From the package root: python3 scripts/aggregate_reanalysis.py data/aggregate_confusion.json
No third-party dependencies. Does not reproduce inference, paired tests, or CIs.
"""
import argparse
import json
import math
from pathlib import Path


def analyze(counts):
    if (len(counts) != 3 or any(len(row) != 3 for row in counts)
            or any(type(n) is not int or n < 0 for row in counts for n in row)):
        raise ValueError('Expected a nonnegative integer 3-by-3 count matrix')
    n = sum(map(sum, counts))
    if n < 2:
        raise ValueError('At least two observations are required')
    human = list(map(sum, counts))
    judge = [sum(row[j] for row in counts) for j in range(3)]
    concordant = sum(counts[i][j] * counts[k][l]
                     for i in range(3) for j in range(3)
                     for k in range(i + 1, 3) for l in range(j + 1, 3))
    discordant = sum(counts[i][j] * counts[k][l]
                    for i in range(3) for j in range(3)
                    for k in range(i + 1, 3) for l in range(j))
    pairs = n * (n - 1) // 2
    untied_human = pairs - sum(x * (x - 1) // 2 for x in human)
    untied_judge = pairs - sum(x * (x - 1) // 2 for x in judge)
    denominator = math.sqrt(untied_human * untied_judge)
    tau = (concordant - discordant) / denominator if denominator else None
    observed = sum((i - j) ** 2 * counts[i][j] for i in range(3) for j in range(3))
    expected = sum((i - j) ** 2 * human[i] * judge[j] / n for i in range(3) for j in range(3))
    classes = []
    for i in range(3):
        tp = counts[i][i]
        classes.append({'label': i, 'human_support': human[i], 'judge_support': judge[i],
                        'precision': tp / judge[i] if judge[i] else None,
                        'recall': tp / human[i] if human[i] else None,
                        'f1': 2 * tp / (human[i] + judge[i]) if human[i] + judge[i] else None})
    return {'n': n, 'tau_b': tau,
            'quadratic_weighted_kappa': 1 - observed / expected if expected else None,
            'exact_agreement': sum(counts[i][i] for i in range(3)) / n,
            'mae': sum(abs(i - j) * counts[i][j] for i in range(3) for j in range(3)) / n,
            'per_class': classes,
            'macro_f1': sum(r['f1'] for r in classes) / 3 if all(r['f1'] is not None for r in classes) else None,
            'always_accurate_exact_agreement': human[2] / n,
            'limitations': 'Aggregate point estimates only; no per-item labels, inference, CIs, baseline correlations, or paired comparisons'}


def self_check():
    assert analyze([[2, 0, 0], [0, 2, 0], [0, 0, 2]])['tau_b'] == 1
    assert analyze([[0, 0, 2], [0, 2, 0], [2, 0, 0]])['tau_b'] == -1
    assert analyze([[0, 0, 1], [0, 0, 1], [0, 0, 1]])['tau_b'] is None
    for invalid in ([[1]], [[-1, 0, 0]] * 3, [[False, 0, 0]] * 3):
        try:
            analyze(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError('Invalid count matrix accepted')


if __name__ == '__main__':
    self_check()
    parser = argparse.ArgumentParser()
    parser.add_argument('counts', type=Path)
    args = parser.parse_args()
    payload = json.loads(args.counts.read_text())
    if (payload['labels'] != [0, 1, 2] or payload['row_axis'] != 'human consensus'
            or payload['column_axis'] != 'saved primary 32B judge'):
        raise ValueError('Unexpected axes or label order')
    print(json.dumps(analyze(payload['counts']), ensure_ascii=False, indent=2, allow_nan=False))
