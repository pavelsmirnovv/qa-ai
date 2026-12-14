import pytest
from fastapi.testclient import TestClient
from refund_api import app

client = TestClient(app)


@pytest.mark.parametrize('amount, expected', [
    (700, True),
    (701, False),
])
def test_refund_check(amount, expected):
    response = client.get(
        '/refund-check',
        params={'paid': 1000, 'refunded': 300, 'amount': amount},
    )
    assert response.status_code == 200
    assert response.json()['allowed'] is expected


def test_amount_must_be_an_integer():
    response = client.get(
        '/refund-check',
        params={'paid': 1000, 'refunded': 300, 'amount': 'abc'},
    )
    assert response.status_code == 422
    assert response.json()['detail'][0]['loc'] == ['query', 'amount']
