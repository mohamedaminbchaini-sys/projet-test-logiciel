# Fiche de soutenance - 20 minutes

## Deroule propose

| Duree | Partie |
|---|---|
| 3 min | Presentation de Practice Test Automation et du site choisi |
| 4 min | Fonctionnalites attribuees et objectifs/risques des plans |
| 4 min | Demonstration des cas manuels et saisie des observations |
| 5 min | Execution automatisee en direct ou lecture du journal reel |
| 2 min | Anomalies observees et solutions appliquees |
| 2 min | Questions du jury |

## Questions probables et reponses courtes

1. **Pourquoi ce site ?**  
   Il propose des pages dediees a la connexion, aux interactions asynchrones et
   aux filtres de tableaux, adaptees a trois fonctionnalites distinctes.

2. **Quels sont les identifiants de test de connexion ?**  
   Le site affiche `student` et `Password123`; ils sont utilises dans LOG-01.

3. **Pourquoi utiliser WebDriverWait ?**  
   Pour attendre un etat observable, notamment la deuxieme ligne dynamique de la
   page Exceptions, sans `time.sleep`.

4. **Comment les cas manuels correspondent-ils aux tests automatiques ?**  
   Les identifiants LOG-01 a TAB-04 sont partages entre le CSV et les noms des
   fonctions pytest, puis rapproches dans le rapport XML.

5. **Comment la capture d'echec est-elle creee ?**  
   Le hook pytest `pytest_runtest_makereport` enregistre une capture dans
   `captures/` quand la phase d'appel d'un test echoue.

6. **Comment le pilote Chrome est-il installe ?**  
   Selenium 4 utilise Selenium Manager; le projet n'ajoute pas
   `webdriver-manager`.

7. **Comment les filtres sont-ils verifies ?**  
   TAB-01 a TAB-04 inspectent chaque ligne visible et comparent la langue, le
   niveau et les inscriptions apres retrait des virgules.

8. **Que signifie un champ vide dans le rapport manuel ?**  
   Il n'a pas encore ete observe/saisi. Le generateur l'affiche comme « A
   completer » et ne transforme pas ce manque en PASS ou FAIL.

9. **Comment une anomalie est-elle declaree ?**  
   Apres reproduction, on consigne les cas concernes, les resultats attendu et
   obtenu, la gravite et la capture dans un fichier ANO-XX.md. Aucune anomalie
   n'est supposee a l'avance.

10. **Quels resultats automatisés presenter ?**  
    Utiliser les resultats reels de `rapports/resultats.xml` et
    `rapports/log_execution.txt`, produits en executant pytest; ne pas annoncer
    les resultats manuels avant leur saisie.

## Éléments à compléter après exécution

- Nom du groupe et noms de famille d'Aziz et Hiba.
- Resultats et commentaires des tests manuels, ainsi que les anomalies observees.
- Difficultes rencontrees, solutions et conclusion du rapport final.
- Mettre a jour les rapports apres chaque modification de resultats manuels.
