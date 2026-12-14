import json
from pathlib import Path

import pytest

EXPECTED = {
    'E': (False, None),
    'F': (False, None),
    'G': (True, '14:20:05 R17 provider_confirmed'),
    'H': (False, None),
    'I': (True, '14:20:05 R17 provider_confirmed'),
}


@pytest.fixture(scope='module')
def answers():
    path = Path(__file__).with_name('eval_actual.json')
    rows = json.loads(path.read_text(encoding='utf-8-sig'))
    assert isinstance(rows, list), 'Ожидаем JSON-массив'
    assert sorted(row['case_id'] for row in rows) == sorted(EXPECTED)
    return {row['case_id']: row for row in rows}


@pytest.mark.parametrize('case_id', list(EXPECTED))
def test_model_answer(answers, case_id):
    row = answers[case_id]
    confirmed, evidence = EXPECTED[case_id]
    assert set(row) == {'case_id', 'confirmed', 'evidence'}
    assert row['confirmed'] is confirmed
    assert row['evidence'] == evidence
