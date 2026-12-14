import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize('amount, expected_text', [
    ('700', 'Возврат разрешён'),
    ('701', 'Возврат недоступен'),
])
def test_refund_result(page: Page, amount, expected_text):
    page.goto('http://127.0.0.1:8000/')
    page.get_by_label('Сумма возврата').fill(amount)
    page.get_by_role('button', name='Проверить').click()
    expect(page.get_by_role('status')).to_have_text(expected_text)
