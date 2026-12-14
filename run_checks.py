import subprocess
import sys
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent
URL = 'http://127.0.0.1:8000/'


def main():
    server = subprocess.Popen(
        [sys.executable, '-m', 'uvicorn', 'refund_api:app',
         '--host', '127.0.0.1', '--port', '8000'],
        cwd=ROOT,
    )
    try:
        for _ in range(40):
            if server.poll() is not None:
                raise RuntimeError(
                    'Uvicorn завершился. '
                    'Проверь, свободен ли порт 8000.'
                )
            try:
                response = httpx.get(URL, timeout=1, trust_env=False)
                if response.status_code == 200:
                    break
            except httpx.TransportError:
                pass
            time.sleep(0.25)
        else:
            raise RuntimeError('Учебный сервер не ответил.')

        return subprocess.run(
            [sys.executable, '-m', 'pytest', 'test_refund.py',
             'test_refund_inprocess.py', 'test_refund_ui.py',
             'test_eval_logs.py'],
            cwd=ROOT,
        ).returncode
    finally:
        if server.poll() is None:
            server.terminate()
        server.wait()


if __name__ == '__main__':
    raise SystemExit(main())
