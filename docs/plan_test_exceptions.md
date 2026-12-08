# Plan de test - Gestion des exceptions et des lignes (EXC)

**Responsable :** Aziz [Nom de famille]  
**Page :** https://practicetestautomation.com/practice-test-exceptions/

## Objectif

Verifier les interactions sur la liste dynamique : ajout asynchrone d'une
deuxieme ligne, edition et sauvegarde d'une valeur, puis retrait de la ligne.

## Perimetre

Quatre parcours couvrent l'ajout, l'edition de la premiere ligne, la sauvegarde
et l'edition de la deuxieme ligne, ainsi que le retrait de cette ligne. Les
exceptions sont evitees par des attentes explicites; le test ne cherche pas a
faire echouer deliberement le script Selenium.

## Risques

1. La page affiche la seconde ligne apres environ cinq secondes; un delai trop
   court provoquerait un faux echec.
2. Les identifiants des boutons ou la structure des lignes peuvent changer.
3. Des tests successifs peuvent laisser un etat residuel si le navigateur n'est
   pas isole par cas.
4. Le comportement asynchrone depend du chargement des scripts du site.

## Criteres

- **Reussite :** la ligne ou le message de confirmation attendu est visible, et
  les valeurs/champs ont l'etat attendu.
- **Echec :** la ligne, la confirmation ou l'etat attendu n'apparait pas dans le
  delai maximal, ou le contenu obtenu differe.
- Chaque cas ouvre une nouvelle session Chrome afin d'isoler son etat.

## Environnement et outils

Windows 11; Google Chrome 158.0.8127.108 observe lors de la preparation;
Python 3.15.2; Selenium 4 (pilote gere par Selenium Manager); pytest; fpdf2.
Outils : Chrome, Selenium WebDriver, WebDriverWait, pytest et fichier CSV de cas.

## Cas couverts

EXC-01 ajout de la seconde ligne; EXC-02 edition et sauvegarde de la premiere
ligne; EXC-03 sauvegarde puis modification de la seconde ligne; EXC-04 retrait
de la seconde ligne. Le delai documente d'environ cinq secondes est pris en
compte dans les attentes.
