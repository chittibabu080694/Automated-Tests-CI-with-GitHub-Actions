import subprocess
import time
import pytest
import sys
import os
import urllib.request

from urllib.error import URLError
@pytest.fixture(scope="session", autouse=True)
def run_app():
    app_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..","app.py"))
    process = subprocess.Popen([sys.executable, app_path])
    time.sleep
    start_time = time.time()
    while True:
        try:
            urllib.request.urlopen("http://127.0.0.1:5000/health")
            break
        except URLError as e:
            print(e)
            if time.time() - start_time > 30:
                process.terminate()
                raise RuntimeError("Server failed to start")
            time.sleep(5)
    yield
    process.terminate()
    process.wait()
    