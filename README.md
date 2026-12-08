# Projet final - Test logiciel manuel et automatise

Site teste : https://practicetestautomation.com/practice/

## Environnement

Windows 11, Python 3, Google Chrome. Selenium 4 utilise Selenium Manager pour
gerer le pilote Chrome : aucun `webdriver-manager` n'est necessaire.

## Installation (PowerShell)

Depuis le dossier `projet-test` :

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Si l'execution des scripts PowerShell est restreinte, activez l'environnement
dans l'invite de commandes avec `venv\Scripts\activate.bat`.

## Tests automatises

Depuis `projet-test`, lancez :

```powershell
python -m pytest -v --junitxml=rapports/resultats.xml > rapports/log_execution.txt
```

Les tests ouvrent Chrome, le maximisent et le ferment apres chaque cas. Une
capture PNG est creee dans `captures/` si un test echoue. Selenium Manager peut
necessiter un acces Internet lors de sa premiere execution.

## Generation des rapports PDF

Apres l'execution des tests, generez les deux rapports et leur copie de livraison :

```powershell
python generer_rapports.py
```

Le rapport manuel lit les resultats saisis dans
`docs/cas_test_manuels.csv`. Avant l'execution manuelle, les colonnes
`resultat_manuel`, `anomalie_id` et `commentaire` restent vides. Les champs
non renseignes sont affiches comme « À compléter » dans les PDF.

## Tests manuels

Consultez les plans dans `docs/plan_test_*.md`, executez les cas de
`docs/cas_test_manuels.csv`, puis consignez les resultats et anomalies observees.
Ne renseignez jamais une anomalie sans observation.

## Etudiants et fonctionnalites

- Etudiant 1 - Mohamed Amine Bchini : connexion (LOG).
- Etudiant 2 - Aziz [Nom de famille] : gestion des exceptions (EXC).
- Etudiant 3 - Hiba [Nom de famille] : filtres du tableau de cours (TAB).

Le nom du groupe et les noms de famille manquants sont à compléter.
