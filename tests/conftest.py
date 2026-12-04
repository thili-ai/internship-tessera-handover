import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


@pytest.fixture(scope="session")
def docs_dir():
    return ROOT / "docs"


@pytest.fixture(scope="session")
def instance():
    return yaml.safe_load((ROOT / "instance.yaml").read_text())
