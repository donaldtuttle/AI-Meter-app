#!/usr/bin/env python3
"""Attach a pinned copy of the public State Dynamics Batch bundle to Recall.

Supply --module PATH and --commit FULL_COMMIT from the same reviewed checkout.
The commit is a provenance label. The module SHA-256 binds the actual bytes.
Add --check for read-only verification. Requires only the Python standard library.
"""

import argparse
import base64
import hashlib
from pathlib import Path
import re
import sys


RECALL = Path(__file__).resolve().parents[1] / 'recall.html'
BASE = '7db227e7b82766fd00a3c9286da6e5a953e441cf9606e4ded56ee2765d97d484'
ORIGIN = 'state-dynamics-engine/apps/simulator/public/assets/batch.js'
INSTALL = "window.ResearchBatch.install(document.getElementById('open-batch'));"
HEADING = '<h1>What changes without recall?</h1>'
BATCH_HEADING = f"""<!-- research-batch:heading -->
<div class="batch-heading">
{HEADING}
<button type="button" id="open-batch">Batch</button>
</div>
<!-- /research-batch:heading -->"""
STYLE = """<!-- research-batch:style -->
<style>
.batch-heading{display:flex;align-items:center;flex-wrap:wrap;gap:9px 16px;margin:5px 0 17px}
.batch-heading h1{margin:0}
#open-batch{background:#e8d59a;color:#101113;border-color:#e8d59a;font-weight:660;padding-inline:18px}
#open-batch:hover{background:#f4e6b9;border-color:#f4e6b9}
#open-batch:focus-visible{outline-color:#e8d59a}
@media print{#open-batch{display:none}}
</style>
<!-- /research-batch:style -->"""


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def csp_hash(text):
    # HTML normalizes line endings before applying the script policy.
    normalized = text.replace('\r\n', '\n').replace('\r', '\n')
    value = hashlib.sha256(normalized.encode('utf-8')).digest()
    return "'sha256-" + base64.b64encode(value).decode('ascii') + "'"


def transform(html, module, commit, reverse=False):
    """Each insertion has a unique inverse, including the two added script hashes."""
    scripts = f"""<!-- research-batch:scripts {ORIGIN} commit={commit} sha256={digest(module)} -->
<script>{module}</script>
<script>{INSTALL}</script>
<!-- /research-batch:scripts -->"""
    policy = "; style-src 'unsafe-inline';"
    changes = [
        (policy, f' {csp_hash(module)} {csp_hash(INSTALL)}; worker-src blob:{policy}'),
        ('</style>\n', '</style>\n' + STYLE + '\n'),
        (HEADING, BATCH_HEADING),
        ('</script></html>', '</script>\n' + scripts + '\n</html>'),
    ]
    for before, after in (reversed(changes) if reverse else changes):
        old, new = (after, before) if reverse else (before, after)
        if html.count(old) != 1:
            raise ValueError('Recall anchor or generated Batch block changed. No files written.')
        html = html.replace(old, new)
    return html


def original(html):
    if digest(html) == BASE:
        return html
    match = re.search(
        r'<!-- research-batch:scripts ' + re.escape(ORIGIN) +
        r' commit=([0-9a-f]{40}) sha256=[0-9a-f]{64} -->\n<script>(.*?)</script>',
        html, re.DOTALL,
    )
    if not match:
        raise ValueError('Unrecognized Recall source or Batch stamp. No files written.')
    commit, module = match.groups()
    base = transform(html, module, commit, reverse=True)
    if digest(base) != BASE:
        raise ValueError('Recall changed outside the Batch blocks. No files written.')
    return base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--module', required=True, type=Path, help='reviewed batch.js')
    parser.add_argument('--commit', required=True, help='40 hexadecimal digits')
    parser.add_argument('--check', action='store_true', help='verify without writing')
    args = parser.parse_args()
    if not re.fullmatch('[0-9a-fA-F]{40}', args.commit):
        parser.error('--commit must be a full 40-digit hexadecimal commit')
    commit = args.commit.lower()
    module = args.module.read_bytes().decode('utf-8')
    if not module.strip() or '\x00' in module or re.search(r'</script', module, re.I):
        raise ValueError('Expected a nonempty, inline-safe UTF-8 script. No files written.')
    actual = RECALL.read_bytes().decode('utf-8')
    base = original(actual)
    expected = transform(base, module, commit)
    if original(expected) != base:
        raise ValueError('Batch insertion did not preserve the Recall source. No files written.')
    if actual != expected:
        if args.check:
            raise ValueError('Recall Batch pin or content is stale. No files written.')
        RECALL.write_bytes(expected.encode('utf-8'))
    print(f'{ORIGIN} commit={commit} sha256={digest(module)}')
    print(f'recall.html sha256={digest(expected)}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
