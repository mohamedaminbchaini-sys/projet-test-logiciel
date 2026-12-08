# Plan de test - Filtres du tableau de cours (TAB)

**Responsable :** Hiba [Nom de famille]  
**Page :** https://practicetestautomation.com/practice-test-table/

## Objectif

Valider le filtrage des cours par langue, niveau et nombre minimal
d'inscriptions, y compris le cumul de ces filtres.

## Perimetre

Quatre parcours : langue Java, niveau Beginner, seuil d'inscriptions 10 000+,
et combinaison Python + Beginner + 10 000+. Le tri et l'ouverture des liens
des cours ne sont pas couverts.

## Risques

1. Le contenu du tableau peut evoluer, ce qui affecterait les donnees disponibles.
2. Les inscriptions contenant des separateurs de milliers peuvent etre lues ou
   comparees incorrectement.
3. Les commandes de filtres sont des radios, cases a cocher et un menu
   personnalise; une interaction inadaptee peut laisser un filtre inactif.
4. Un changement des attributs HTML rendrait les selecteurs obsoletes.

## Criteres

- **Reussite :** toutes les lignes visibles respectent le ou les filtres choisis
  et au moins une ligne correspond aux cas ou le jeu de donnees actuel en
  contient.
- **Echec :** une ligne hors critere apparait, ou aucun resultat n'apparait
  alors que le jeu de donnees consulte fournit une correspondance.
- Les seuils sont verifies numeriquement apres retrait des separateurs de milliers.

## Environnement et outils

Windows 11; Google Chrome 158.0.8127.108 observe lors de la preparation;
Python 3.15.2; Selenium 4 (pilote gere par Selenium Manager); pytest; fpdf2.
Outils : Chrome, Selenium WebDriver, WebDriverWait, pytest et fichier CSV de cas.

## Cas couverts

TAB-01 langue Java; TAB-02 niveau Beginner uniquement; TAB-03 inscriptions
minimales 10 000; TAB-04 combinaison Python, Beginner et 10 000+. La page et ses
controles ont ete consultes en ligne lors de la preparation.
