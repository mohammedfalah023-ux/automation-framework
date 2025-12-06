import os
import yaml
import pytest
from utils.driver_factory import create_driver

BASE_DIR = os.path.dirname(__file__)

def load_config():
    path = os.path.join(BASE_DIR, "config", "credentials.yaml")
    with open(path) as f:
        return yaml.safe_load(f)

@pytest.fixture(scope="session")
def config():
    return load_config()

@pytest.fixture(scope="function")
def driver(request, config):
    headless = True
    if os.getenv("HEADLESS") == "false":
        headless = False
    d = create_driver(headless=headless)

    def fin():
        try:
            d.quit()
        except Exception:
            pass

    request.addfinalizer(fin)
    return d
