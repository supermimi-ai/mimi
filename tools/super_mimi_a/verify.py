"""Check a Super Mimi A plan without running the planner or the scanner."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

RULES = ('coverage_unsupported', 'coverage_unparsed_python')
KEYS = ('same_parent',) + RULES
PRICES = ('one', 'rule', 'dir')
ROW_TYPES = ('coverage_gaps', 'review_findings', 'analysis_errors', 'reasons')
CONTROL = re.compile(r'[\x00-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069]')
RULE_PATH = re.compile(r'(coverage_unsupported|coverage_unparsed_python):([^:\\]+)')


def need(valid, message):
    if not valid:
        raise ValueError(message)


def fields(value, keys, message):
    need(type(value) is dict and set(value) == set(keys), message)


def unique(pairs):
    out = {}
    for key, value in pairs:
        need(key not in out, 'duplicate JSON key')
        out[key] = value
    return out


def invalid_number(_):
    raise ValueError('invalid number')


def read(file):
    path = Path(file)
    need(path.is_file() and path.stat().st_size <= 4194304, 'expected a file up to 4 MiB')
    raw = path.read_bytes()
    doc = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique, parse_constant=invalid_number)
    need(type(doc) is dict, 'expected a JSON object')
    return doc, hashlib.sha256(raw).hexdigest()


def report(doc):
    need(doc['tool'] == 'Mimi (\u54aa\u54aa\u5927\u738b)' and doc['version'] in ('1.1.2-rc7', '1.1.2-rc8')
         and doc['mode'] == 'guard' and doc['ai_triage_provider'] == 'none'
         and doc['git_history'] is None, 'wrong report profile')
    need(type(doc['units_scanned']) in (int, float) and doc['units_scanned'] == 1
         and type(doc['results']) is list and len(doc['results']) == 1, 'expected a single target')
    u = doc['results'][0]
    v = doc['overall_verdict']
    need(v in ('ABSTAIN', 'CLEAN') and v == u['verdict']
         and u['coverage_profile'] == 'strict_package', 'unsupported verdict or profile')
    for k in ('clean', 'abstain', 'alert', 'error'):
        count = doc[k + '_count']
        need(type(count) in (int, float) and count == int(k.upper() == v), 'invalid counters')
    rows = {}
    for k in ROW_TYPES:
        need(type(u[k]) is list and len(u[k]) <= 4000, 'invalid item list')
        for s in u[k]:
            need(type(s) is str and s.strip().strip('\ufeff').strip()
                 and len(s.encode('utf-16-le')) <= 4096 and not CONTROL.search(s), 'invalid row text')
            rows[s] = None
    need(not u['analysis_errors'] and u['coverage_complete'] is (not u['coverage_gaps']),
         'check analysis errors and coverage status')
    need(v != 'CLEAN' or not (u['coverage_gaps'] or u['review_findings']), 'CLEAN conflicts with gaps')
    need(len(rows) <= 2000 and (v != 'ABSTAIN' or rows), 'invalid record count')
    need(not any(row.startswith('coverage_no_analyzable_files:') for row in rows),
         'no analyzable files in a scan, use unpacked directories')
    return list(rows)


def policy(prices, permissions):
    fields(prices, PRICES, 'incorrect price keys')
    fields(permissions, KEYS, 'missing or unknown permission')
    need(all(type(permissions[k]) is bool for k in KEYS), 'permissions must be booleans')
    need(all(type(prices[k]) is int and 1 <= prices[k] <= 10000 for k in PRICES), 'invalid price')
    return {'permissions': permissions, 'prices': prices}


def offers(items, prices, permissions):
    # Action IDs use the first eligible row in the original target, before locking.
    groups = {}
    index = {}
    for j, s in enumerate(items):
        groups['i' + str(j)] = [j]
        m = RULE_PATH.fullmatch(s)
        if not m:
            continue
        parts = m[2].split('/')
        if any(seg in {'', '.', '..'} for seg in parts):
            continue
        for tag, key, val in [('r', m[1], m[1]), ('d', 'same_parent', '/'.join(parts[:-1]) or '.')]:
            if permissions[key]:
                action = index.setdefault((tag, val), tag + str(j))
                groups.setdefault(action, []).append(j)
    kinds = {'r': 'rule', 'd': 'dir', 'i': 'one'}
    return {name: (prices[kinds[name[0]]], indices) for name, indices in groups.items()}


def proof(cert, n, opts, lock):
    fields(cert, ('cost', 'actions', 'dual'), 'invalid proof keys')
    cost, chosen, weights = cert['cost'], cert['actions'], cert['dual']
    need(type(cost) is int and type(chosen) is list and all(type(a) is str and a in opts for a in chosen),
         'invalid cost or forbidden action')
    need(len(chosen) == len(set(chosen)), 'duplicate action')
    need(type(weights) is list and len(weights) == n
         and all(type(t) is int and t >= 0 for t in weights), 'invalid dual weights')
    paid = 0
    if lock >= 0:
        single = 'i' + str(lock)
        need(single in chosen and weights[lock] == 0, 'incorrect lock or double counting')
        paid = opts[single][0]
    seen = set()
    total = 0
    for action in chosen:
        price, rows = opts[action]
        total += price
        seen.update(rows)
    need(len(seen) == n and total == cost, 'incomplete coverage or wrong price')
    # Check every available action, including those the submitted plan omits.
    for price, rows in opts.values():
        need(sum(weights[j] for j in rows) <= price, 'infeasible lower bound')
    need(paid + sum(weights) == total, 'lower bound does not meet cost')
    return total


def verify(left, right, receipt, reference=None):
    a, ha = read(left)
    b, hb = read(right)
    doc, _ = read(receipt)
    common = {'schema', 'inputs', 'prices', 'locked', 'free', 'fixed'}
    version = doc['schema']
    if version == 'mimi-a-plan/1':
        fields(doc, common, 'invalid legacy receipt')
        old = doc['prices']
        fields(old, (*PRICES, 'batch'), 'invalid legacy policy')
        config = policy({k: old[k] for k in PRICES}, dict.fromkeys(KEYS, old['batch']))
    elif version == 'mimi-a-plan/2':
        fields(doc, common | {'permissions', 'delta'}, 'invalid v2 receipt fields')
        config = policy(doc['prices'], doc['permissions'])
    else:
        raise ValueError('unknown schema')
    if reference is not None:
        ref, _ = read(reference)
        fields(ref, ('permissions', 'prices'), 'invalid reference policy')
        need(config == policy(ref['prices'], ref['permissions']), 'reference policy mismatch')
    need(doc['inputs'] == [ha, hb], 'input bytes or direction changed')
    first, target = report(a), report(b)
    n, lock = len(target), doc['locked']
    need(n and type(lock) is int and -1 <= lock < n, 'invalid locked row or empty target')
    opts = offers(target, **config)
    free = proof(doc['free'], n, opts, -1)
    fixed = proof(doc['fixed'], n, opts, lock)
    delta = fixed - free
    need(0 <= delta <= (config['prices']['one'] if lock >= 0 else 0), 'invalid lock penalty')
    if version == 'mimi-a-plan/2':
        need(type(doc['delta']) is int and doc['delta'] == delta, 'incorrect delta')
    return dict(schema=version, right=n, shared=len(set(first).intersection(target)),
                free=free, fixed=fixed, delta=delta, locked_row=lock + 1 if lock >= 0 else 'none',
                policy='matched' if reference is not None else 'self-declared', **config)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline')
    parser.add_argument('target')
    parser.add_argument('receipt')
    parser.add_argument('--policy', help='Independently approved JSON permissions and prices')
    args = parser.parse_args()
    try:
        result = verify(args.baseline, args.target, args.receipt, args.policy)
    except (ValueError, TypeError, IndexError, KeyError, OSError, RecursionError) as exc:
        detail = str(exc) if type(exc) is ValueError else type(exc).__name__
        sys.exit('REJECTED: ' + detail[:160])
    print('VERIFIED plan only |', ' '.join(f'{k}={v}' for k, v in result.items()))
    print('This checks the stated model only. It does not authenticate reports or approve a release.')


if __name__ == '__main__':
    main()
