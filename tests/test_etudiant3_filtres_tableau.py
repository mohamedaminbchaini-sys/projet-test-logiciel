"""Tests des filtres du tableau de cours - Hiba [Nom de famille]."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_TABLEAU = "https://practicetestautomation.com/practice-test-table/"


class PageTableauCours:
    """Selecteurs stables et actions des filtres du tableau."""

    def __init__(self, driver):
        self.driver = driver
        self.attente = WebDriverWait(driver, 10)

    def ouvrir(self):
        self.driver.get(URL_TABLEAU)
        self.attente.until(EC.visibility_of_element_located((By.ID, "courses_table")))

    def lignes_visibles(self):
        return [
            ligne
            for ligne in self.driver.find_elements(
                By.CSS_SELECTOR, "#courses_table tbody tr"
            )
            if ligne.is_displayed()
        ]

    def choisir_inscriptions_minimales(self, valeur):
        self.driver.find_element(
            By.CSS_SELECTOR, "#enrollDropdown .dropdown-button"
        ).click()
        option = self.attente.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, f"#enrollDropdown li[data-value='{valeur}']")
            )
        )
        option.click()


def test_TAB_01_filtrer_langue_java(driver):
    """Precondition : tableau au defaut. Etapes : choisir Java et lire les lignes.
    Attendu : au moins un cours visible et tous les cours visibles sont en Java.
    """
    page = PageTableauCours(driver)
    page.ouvrir()
    driver.find_element(By.CSS_SELECTOR, "input[name='lang'][value='Java']").click()

    lignes = page.lignes_visibles()
    assert lignes, "Au moins un cours Java devrait etre visible."
    langues = {ligne.find_element(By.CSS_SELECTOR, "[data-col='language']").text for ligne in lignes}
    assert langues == {"Java"}, f"Seuls les cours Java sont attendus, obtenus {langues!r}"


def test_TAB_02_filtrer_niveau_beginner(driver):
    """Precondition : tous les niveaux coches. Etapes : decocher Intermediate et Advanced.
    Attendu : au moins une ligne visible, et chaque cours visible est Beginner.
    """
    page = PageTableauCours(driver)
    page.ouvrir()
    for niveau in ("Intermediate", "Advanced"):
        driver.find_element(
            By.CSS_SELECTOR, f"input[name='level'][value='{niveau}']"
        ).click()

    lignes = page.lignes_visibles()
    assert lignes, "Au moins un cours Beginner devrait etre visible."
    niveaux = {ligne.find_element(By.CSS_SELECTOR, "[data-col='level']").text for ligne in lignes}
    assert niveaux == {"Beginner"}, (
        f"Seuls les cours Beginner sont attendus, obtenus {niveaux!r}"
    )


def test_TAB_03_filtrer_inscriptions_10000(driver):
    """Precondition : filtres par defaut. Etapes : choisir le seuil 10 000+.
    Attendu : au moins un cours visible et chaque valeur est superieure ou egale a 10 000.
    """
    page = PageTableauCours(driver)
    page.ouvrir()
    page.choisir_inscriptions_minimales("10000")

    lignes = page.lignes_visibles()
    assert lignes, "Au moins un cours avec 10 000 inscriptions devrait etre visible."
    inscriptions = [
        int(
            ligne.find_element(By.CSS_SELECTOR, "[data-col='enrollments']")
            .text.replace(",", "")
            .strip()
        )
        for ligne in lignes
    ]
    assert all(nombre >= 10000 for nombre in inscriptions), (
        f"Toutes les valeurs doivent etre >= 10000, obtenues {inscriptions!r}"
    )


def test_TAB_04_combiner_python_beginner_10000(driver):
    """Precondition : filtres par defaut. Etapes : Python, Beginner et 10 000+.
    Attendu : chaque ligne visible respecte simultanement les trois filtres.
    """
    page = PageTableauCours(driver)
    page.ouvrir()
    driver.find_element(By.CSS_SELECTOR, "input[name='lang'][value='Python']").click()
    for niveau in ("Intermediate", "Advanced"):
        driver.find_element(
            By.CSS_SELECTOR, f"input[name='level'][value='{niveau}']"
        ).click()
    page.choisir_inscriptions_minimales("10000")

    lignes = page.lignes_visibles()
    assert lignes, "Au moins un cours Python Beginner avec 10 000 inscriptions est attendu."
    for ligne in lignes:
        langue = ligne.find_element(By.CSS_SELECTOR, "[data-col='language']").text
        niveau = ligne.find_element(By.CSS_SELECTOR, "[data-col='level']").text
        nombre = int(
            ligne.find_element(By.CSS_SELECTOR, "[data-col='enrollments']")
            .text.replace(",", "")
            .strip()
        )
        assert langue == "Python", f"Langue attendue Python, obtenue {langue!r}"
        assert niveau == "Beginner", f"Niveau attendu Beginner, obtenu {niveau!r}"
        assert nombre >= 10000, f"Seuil attendu >= 10000, obtenu {nombre}"
