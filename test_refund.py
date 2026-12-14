import pytest
from refund_rules import can_refund


@pytest.mark.parametrize('refunded, amount, expected', [
    (300, 700, True),
    (300, 701, False),
    (300, 0, False),
    (300, -1, False),
    (0, 1000, True),
    (1000, 1, False),
])
def test_can_refund(refunded, amount, expected):
    assert can_refund(1000, refunded, amount) == expected
