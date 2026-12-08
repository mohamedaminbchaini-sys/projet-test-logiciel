"""Configuration commune des tests Selenium."""

from datetime import datetime
from pathlib import Path
import re

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


ROOT = Path(__file__).resolve().parents[1]
CAPTURES_DIR = ROOT / "captures"


@pytest.fixture
def driver():
    """Ouvre Chrome maximise et le ferme apres chaque cas."""
    options = Options()
    options.add_argument("--start-maximized")
    navigateur = webdriver.Chrome(options=options)
    navigateur.maximize_window()
    try:
        yield navigateur
    finally:
        navigateur.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Enregistre une capture quand la phase d'execution d'un test echoue."""
    resultat = yield
    rapport = resultat.get_result()
    if rapport.when != "call" or not rapport.failed:
        return

    navigateur = item.funcargs.get("driver")
    if navigateur is None:
        return

    CAPTURES_DIR.mkdir(parents=True, exist_ok=True)
    nom_test = re.sub(r"[^A-Za-z0-9_.-]", "_", item.name)
    horodatage = datetime.now().strftime("%Y%m%d_%H%M%S")
    chemin = CAPTURES_DIR / f"{nom_test}_{horodatage}.png"
    if not navigateur.save_screenshot(str(chemin)):
        raise RuntimeError(f"Impossible d'enregistrer la capture d'echec : {chemin}")
