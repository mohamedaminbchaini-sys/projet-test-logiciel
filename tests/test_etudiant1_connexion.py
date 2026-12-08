"""Tests de connexion - Mohamed Amine Bchini."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL_CONNEXION = "https://practicetestautomation.com/practice-test-login/"


class PageConnexion:
    """Actions et verifications partagees pour la page de connexion."""

    def __init__(self, driver):
        self.driver = driver
        self.attente = WebDriverWait(driver, 10)

    def ouvrir(self):
        self.driver.get(URL_CONNEXION)
        self.attente.until(EC.visibility_of_element_located((By.ID, "username")))

    def se_connecter(self, nom, mot_de_passe):
        self.driver.find_element(By.ID, "username").send_keys(nom)
        self.driver.find_element(By.ID, "password").send_keys(mot_de_passe)
        self.driver.find_element(By.ID, "submit").click()


def test_LOG_01_connexion_valide(driver):
    """Precondition : page accessible. Etapes : saisir les identifiants valides et soumettre.
    Attendu : URL de succes, message de bienvenue et bouton Log out visibles.
    """
    page = PageConnexion(driver)
    page.ouvrir()
    page.se_connecter("student", "Password123")

    page.attente.until(EC.url_contains("/logged-in-successfully/"))
    assert driver.current_url == "https://practicetestautomation.com/logged-in-successfully/", (
        f"URL attendue https://practicetestautomation.com/logged-in-successfully/, "
        f"obtenue {driver.current_url}"
    )
    message = page.attente.until(
        EC.visibility_of_element_located((By.TAG_NAME, "body"))
    ).text
    assert "Congratulations" in message or "successfully logged in" in message, (
        f"Message de connexion reussie attendu, obtenu : {message!r}"
    )
    bouton = page.attente.until(
        EC.visibility_of_element_located((By.LINK_TEXT, "Log out"))
    )
    assert bouton.is_displayed(), "Le bouton Log out devrait etre visible."


def test_LOG_02_nom_utilisateur_invalide(driver):
    """Precondition : page accessible. Etapes : soumettre un nom invalide.
    Attendu : le message exact « Your username is invalid! » est visible.
    """
    page = PageConnexion(driver)
    page.ouvrir()
    page.se_connecter("incorrectUser", "Password123")

    erreur = page.attente.until(
        EC.visibility_of_element_located((By.ID, "error"))
    ).text
    assert erreur == "Your username is invalid!", (
        f"Message attendu 'Your username is invalid!', obtenu {erreur!r}"
    )


def test_LOG_03_mot_de_passe_invalide(driver):
    """Precondition : page accessible. Etapes : soumettre un mot de passe invalide.
    Attendu : le message exact « Your password is invalid! » est visible.
    """
    page = PageConnexion(driver)
    page.ouvrir()
    page.se_connecter("student", "incorrectPassword")

    erreur = page.attente.until(
        EC.visibility_of_element_located((By.ID, "error"))
    ).text
    assert erreur == "Your password is invalid!", (
        f"Message attendu 'Your password is invalid!', obtenu {erreur!r}"
    )
