"""Check package structure, local Markdown links, and evaluation fixtures."""
import json
import hashlib
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'chinese-expression'


def main():
    entries = list((ROOT / 'skills').rglob('SKILL.md'))
    assert {p.parent.name for p in entries} == {'chinese-expression', 'chinese-expression-review'}, 'Expected original paired entries'
    entry = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
    assert entry.startswith('---\nname: chinese-expression\n')
    assert len(entry.split('---', 2)) == 3
    assert 'description:' in entry.split('---', 2)[1]
    for document in ROOT.rglob('*.md'):
        text = document.read_text(encoding='utf-8')
        for link in re.findall(r'\[[^\]]*\]\(([^)\s]+)\)', text):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:|^#', link):
                continue
            target = (document.parent / link.split('#')[0]).resolve()
            assert target.is_relative_to(ROOT), f'Outside package: {document}: {link}'
            assert target.exists(), f'Missing reference: {document}: {link}'
    ui = (SKILL / 'agents' / 'openai.yaml').read_text(encoding='utf-8')
    assert '$chinese-expression' in ui
    baseline = json.loads((ROOT / 'baseline-manifest.json').read_text(encoding='utf-8'))
    for original in baseline['files']:
        data = (ROOT / original['path']).read_bytes()
        if original['check'] == 'prefix':
            data = data[:original['bytes']]
        assert hashlib.sha256(data).hexdigest() == original['sha256'], f'Original file changed: {original["path"]}'
    cases = json.loads((ROOT / 'evals' / 'cases.json').read_text(encoding='utf-8'))
    assert len({case['id'] for case in cases}) == len(cases) >= 8
    for case in cases:
        assert case['request'] and case['expected'] and case['failure_conditions']
    print(f'PASS: original paired structure, {len(baseline["files"])} original files preserved, local references, {len(cases)} behavioral fixtures')
    print('Behavioral fixtures were not executed against a model.')


if __name__ == '__main__':
    main()
