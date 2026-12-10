import subprocess
import time
import pytest
import urllib.request
from urllib.error import URLError

@pytest.fixture(scope="session", autouse=True)
def run_app():
    process = subprocess.Popen(["python", "app.py"])
    start_time = time.time()
    while True:
        try:
            urllib.request.urlopen("http://127.0.0.1:5000")
            break
        except URLError:
            if time.time() - start_time > 30:
                process.terminate()
                raise RuntimeError("Server failed to start")
            time.sleep(0.5)
    yield
    process.terminate()
    process.wait()