"""Tests des interactions de la page Exceptions - Aziz [Nom de famille]."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_EXCEPTIONS = "https://practicetestautomation.com/practice-test-exceptions/"


class PageExceptions:
    """Actions sur les lignes de la page de gestion des exceptions."""

    def __init__(self, driver):
        self.driver = driver
        self.attente = WebDriverWait(driver, 12)

    def ouvrir(self):
        self.driver.get(URL_EXCEPTIONS)
        self.attente.until(EC.visibility_of_element_located((By.ID, "row1")))

    def ajouter_ligne(self):
        self.driver.find_element(By.ID, "add_btn").click()
        return self.attente.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#row2 input"))
        )


def test_EXC_01_ajouter_deuxieme_ligne(driver):
    """Precondition : page chargee avec Row 1. Etapes : cliquer Add et attendre.
    Attendu : Row 2 et la confirmation d'ajout sont visibles.
    """
    page = PageExceptions(driver)
    page.ouvrir()
    page.ajouter_ligne()

    ligne = page.attente.until(
        EC.visibility_of_element_located((By.ID, "row2"))
    )
    confirmation = page.attente.until(
        EC.visibility_of_element_located((By.ID, "confirmation"))
    ).text
    assert ligne.is_displayed(), "Row 2 devrait etre visible apres Add."
    assert confirmation == "Row 2 was added", (
        f"Confirmation attendue 'Row 2 was added', obtenue {confirmation!r}"
    )


def test_EXC_02_modifier_et_sauvegarder_row1(driver):
    """Precondition : Row 1 presente. Etapes : Edit, remplacer le texte, Save.
    Attendu : valeur modifiee, champ desactive et confirmation de sauvegarde.
    """
    page = PageExceptions(driver)
    page.ouvrir()
    champ = page.driver.find_element(By.CSS_SELECTOR, "#row1 input")
    page.driver.find_element(By.CSS_SELECTOR, "#row1 #edit_btn").click()
    champ.clear()
    champ.send_keys("aliment-test")
    page.driver.find_element(By.CSS_SELECTOR, "#row1 #save_btn").click()

    assert champ.get_attribute("value") == "aliment-test", (
        f"Valeur attendue 'aliment-test', obtenue {champ.get_attribute('value')!r}"
    )
    assert not champ.is_enabled(), "Le champ Row 1 devrait etre desactive apres Save."
    confirmation = page.driver.find_element(By.ID, "confirmation").text
    assert confirmation == "Row 1 was saved", (
        f"Confirmation attendue 'Row 1 was saved', obtenue {confirmation!r}"
    )


def test_EXC_03_sauvegarder_et_modifier_row2(driver):
    """Precondition : Add disponible. Etapes : ajouter, sauvegarder, re-editer et sauver.
    Attendu : Row 2 contient le texte modifie, est desactive et confirme Save.
    """
    page = PageExceptions(driver)
    page.ouvrir()
    champ = page.ajouter_ligne()
    champ.send_keys("premier-texte")
    page.driver.find_element(By.CSS_SELECTOR, "#row2 #save_btn").click()
    page.attente.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#row2 #edit_btn")))
    page.driver.find_element(By.CSS_SELECTOR, "#row2 #edit_btn").click()
    champ.clear()
    champ.send_keys("texte-modifie")
    page.driver.find_element(By.CSS_SELECTOR, "#row2 #save_btn").click()

    assert champ.get_attribute("value") == "texte-modifie", (
        f"Valeur attendue 'texte-modifie', obtenue {champ.get_attribute('value')!r}"
    )
    assert not champ.is_enabled(), "Le champ Row 2 devrait etre desactive apres Save."
    confirmation = page.driver.find_element(By.ID, "confirmation").text
    assert confirmation == "Row 2 was saved", (
        f"Confirmation attendue 'Row 2 was saved', obtenue {confirmation!r}"
    )


def test_EXC_04_retirer_row2(driver):
    """Precondition : Add disponible. Etapes : ajouter Row 2 puis cliquer Remove.
    Attendu : Row 2 est masquee et la confirmation indique son retrait.
    """
    page = PageExceptions(driver)
    page.ouvrir()
    page.ajouter_ligne()
    page.driver.find_element(By.ID, "remove_btn").click()

    page.attente.until(EC.invisibility_of_element_located((By.ID, "row2")))
    confirmation = page.driver.find_element(By.ID, "confirmation").text
    assert confirmation == "Row 2 was removed", (
        f"Confirmation attendue 'Row 2 was removed', obtenue {confirmation!r}"
    )
