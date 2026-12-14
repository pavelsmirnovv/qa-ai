from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from refund_rules import can_refund

app = FastAPI()


@app.get('/refund-check')
def refund_check(paid: int, refunded: int, amount: int):
    return {'allowed': can_refund(paid, refunded, amount)}


@app.get('/', response_class=HTMLResponse)
def refund_page():
    return """
<!doctype html>
<html lang="ru">
<meta charset="utf-8">
<title>Проверка возврата</title>
<h1>Проверка возврата</h1>
<p>Платёж: 1000 ₽. Уже вернули: 300 ₽.</p>
<form id="refund-form">
  <label for="amount">Сумма возврата</label>
  <input id="amount" name="amount" type="number" required>
  <button type="submit">Проверить</button>
</form>
<p id="result" role="status"></p>
<script>
document
  .querySelector('#refund-form')
  .addEventListener('submit', async (event) => {
  event.preventDefault();
  const amount = new FormData(event.currentTarget).get('amount');
  const params = new URLSearchParams({paid: '1000', refunded: '300', amount});
  const result = document.querySelector('#result');
  try {
    const response = await fetch('/refund-check?' + params);
    if (!response.ok) throw new Error('API error');
    const data = await response.json();
    result.textContent = data.allowed === true
      ? 'Возврат разрешён'
      : 'Возврат недоступен';
  } catch {
    result.textContent = 'Не удалось выполнить проверку';
  }
});
</script>
</html>
"""
