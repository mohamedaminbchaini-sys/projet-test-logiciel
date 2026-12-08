# Plan de test - Connexion (LOG)

**Responsable :** Mohamed Amine Bchini  
**Page :** https://practicetestautomation.com/practice-test-login/

## Objectif

Verifier que la page accepte les identifiants documentes et presente des
messages d'erreur explicites pour un nom d'utilisateur ou un mot de passe
incorrect.

## Perimetre

Trois parcours : connexion valide, nom d'utilisateur invalide et mot de passe
invalide. La deconnexion, la securite des comptes et les navigateurs autres que
Chrome ne sont pas evalues.

## Risques

1. Une modification du formulaire ou de ses identifiants HTML rend les
   selecteurs Selenium obsoletes.
2. Une redirection ou une latence reseau peut retarder l'affichage du resultat.
3. Un changement des identifiants de demonstration ou des textes d'erreur
   invalide les resultats attendus.

## Criteres

- **Reussite :** chaque parcours produit l'URL, le texte ou l'etat attendu du
  cas correspondant.
- **Echec :** resultat absent ou different de l'attendu, ou page inaccessible.
- Aucun resultat manuel n'est presuppose : il est a saisir apres execution.

## Environnement et outils

Windows 11; Google Chrome 158.0.8127.108 observe lors de la preparation;
Python 3.15.2; Selenium 4 (pilote gere par Selenium Manager); pytest; fpdf2.
Outils : Chrome, Selenium WebDriver, WebDriverWait, pytest et fichier CSV de cas.

## Cas couverts

LOG-01 connexion avec `student` / `Password123`; LOG-02 nom d'utilisateur
invalide; LOG-03 mot de passe invalide. Les etapes et resultats attendus sont
definis dans `cas_test_manuels.csv`.
