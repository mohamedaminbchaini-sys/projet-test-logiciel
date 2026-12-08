"""Genere les rapports PDF a partir des resultats et observations disponibles."""

from __future__ import annotations

import csv
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import MethodReturnValue


ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
RAPPORTS = ROOT / "rapports"
ANOMALIES = ROOT / "anomalies"
CAPTURES = ROOT / "captures"
LIVRAISON = ROOT / "livraison"
SITE = "https://practicetestautomation.com/practice/"
A_COMPLETER = "À compléter"
PLANS = [
    ("Connexion", "plan_test_connexion.md", "LOG"),
    ("Gestion des exceptions", "plan_test_exceptions.md", "EXC"),
    ("Filtres du tableau de cours", "plan_test_filtres_tableau.md", "TAB"),
]
NOMS = {
    "LOG": "Mohamed Amine Bchini",
    "EXC": "Aziz [Nom de famille]",
    "TAB": "Hiba [Nom de famille]",
}
ID_CAS = re.compile(r"(LOG|EXC|TAB)[_-]\d{2}")
REMPLACEMENTS = str.maketrans(
    {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u2026": "...",
        "\u2192": "->",
        "\u2265": ">=",
        "\u00a0": " ",
    }
)


def texte_pdf(valeur) -> str:
    """Normalise les caracteres hors latin-1 des polices PDF standard."""
    valeur = str(valeur or "").translate(REMPLACEMENTS)
    return valeur.encode("latin-1", errors="replace").decode("latin-1")


class RapportPDF(FPDF):
    """En-tete et pied de page communs aux deux rapports."""

    def header(self):
        self.set_font("Helvetica", "B", 9)
        self.cell(0, 6, texte_pdf("Projet final - Test logiciel"), align="R")
        self.ln(9)

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "", 8)
        self.cell(0, 8, texte_pdf(f"Page {self.page_no()}"), align="C")


def nouveau_pdf() -> RapportPDF:
    pdf = RapportPDF()
    pdf.set_auto_page_break(auto=True, margin=16)
    pdf.set_margins(10, 12, 10)
    pdf.add_page()
    return pdf


def titre(pdf: FPDF, contenu: str, niveau: int = 1):
    taille = {1: 16, 2: 12, 3: 10}[niveau]
    pdf.set_font("Helvetica", "B", taille)
    pdf.multi_cell(0, 7 if niveau == 1 else 6, texte_pdf(contenu))
    pdf.ln(1)


def paragraphe(pdf: FPDF, contenu: str, taille: int = 9):
    pdf.set_font("Helvetica", "", taille)
    pdf.multi_cell(0, 4.5, texte_pdf(contenu))
    pdf.ln(1)


def dessiner_tableau(pdf: FPDF, entetes: list[str], lignes: list[list[str]], largeurs: list[float]):
    """Dessine un tableau multi-ligne avec en-tete gras et sauts de page."""
    hauteur_ligne = 4
    x_depart = pdf.l_margin

    def ligne_tableau(valeurs, entete=False):
        style = "B" if entete else ""
        pdf.set_font("Helvetica", style, 7.5 if entete else 7)
        textes = [texte_pdf(v) for v in valeurs]
        nb_lignes = [
            max(
                1,
                len(
                    pdf.multi_cell(
                        largeur,
                        hauteur_ligne,
                        texte,
                        dry_run=True,
                        output=MethodReturnValue.LINES,
                    )
                ),
            )
            for largeur, texte in zip(largeurs, textes)
        ]
        hauteur = max(nb_lignes) * hauteur_ligne
        if not entete and pdf.get_y() + hauteur > pdf.page_break_trigger:
            pdf.add_page()
            ligne_tableau(entetes, entete=True)
        y = pdf.get_y()
        for largeur, texte in zip(largeurs, textes):
            x = pdf.get_x()
            pdf.multi_cell(
                largeur,
                hauteur_ligne,
                texte,
                border=1,
                new_x="RIGHT",
                new_y="TOP",
            )
            pdf.set_xy(x + largeur, y)
        pdf.set_xy(x_depart, y + hauteur)

    ligne_tableau(entetes, entete=True)
    for ligne in lignes:
        ligne_tableau(ligne)
    pdf.ln(2)


def lire_cas() -> list[dict[str, str]]:
    with (DOCS / "cas_test_manuels.csv").open(
        encoding="utf-8", newline=""
    ) as fichier:
        return list(csv.DictReader(fichier, delimiter=";"))


def lire_resultats_auto() -> dict[str, str]:
    chemin = RAPPORTS / "resultats.xml"
    if not chemin.exists():
        return {}
    racine = ET.parse(chemin).getroot()
    resultats = {}
    for cas in racine.iter("testcase"):
        correspondance = ID_CAS.search(cas.attrib.get("name", ""))
        if correspondance is None:
            continue
        identifiant = correspondance.group(0).replace("_", "-")
        if cas.find("failure") is not None or cas.find("error") is not None:
            resultats[identifiant] = "FAIL"
        elif cas.find("skipped") is not None:
            resultats[identifiant] = "SKIP"
        else:
            resultats[identifiant] = "PASS"
    return resultats


def lire_anomalies() -> list[tuple[str, str]]:
    fichiers = sorted(ANOMALIES.glob("ANO-*.md"))
    return [(fichier.stem, fichier.read_text(encoding="utf-8")) for fichier in fichiers]


def lire_journal() -> str:
    """Lit le journal PowerShell UTF-16 ou le journal UTF-8 d'un shell classique."""
    chemin = RAPPORTS / "log_execution.txt"
    contenu = chemin.read_bytes()
    if contenu.startswith((b"\xff\xfe", b"\xfe\xff")):
        return contenu.decode("utf-16")
    return contenu.decode("utf-8-sig", errors="replace")


def statut_manuel(cas: dict[str, str]) -> str:
    return cas.get("resultat_manuel", "").strip() or A_COMPLETER


def generer_rapport_manuel(cas: list[dict[str, str]], resultats: dict[str, str], anomalies):
    pdf = nouveau_pdf()
    titre(pdf, "Rapport de test manuel", 1)
    paragraphe(pdf, f"Site choisi : {SITE}")
    paragraphe(
        pdf,
        "Les resultats manuels restent a completer par les etudiants apres "
        "execution des cas. Les plans et resultats automatises sont inclus pour "
        "faciliter la comparaison.",
    )

    for fonctionnalite, fichier_plan, prefixe in PLANS:
        titre(pdf, f"Plan de test - {fonctionnalite}", 2)
        paragraphe(pdf, (DOCS / fichier_plan).read_text(encoding="utf-8"))
        cas_fonction = [ligne for ligne in cas if ligne["ID"].startswith(prefixe + "-")]
        lignes_tableau = [
            [
                ligne["ID"],
                ligne["titre"],
                ligne["resultat_attendu"],
                statut_manuel(ligne),
            ]
            for ligne in cas_fonction
        ]
        dessiner_tableau(
            pdf,
            ["ID", "Titre", "Resultat attendu", "Resultat manuel"],
            lignes_tableau,
            [18, 38, 91, 43],
        )
        titre(pdf, "Resultats d'execution", 3)
        lignes_statut = [
            [ligne["ID"], statut_manuel(ligne), resultats.get(ligne["ID"], A_COMPLETER)]
            for ligne in cas_fonction
        ]
        dessiner_tableau(pdf, ["ID", "Manuel", "Automatise"], lignes_statut, [30, 70, 90])
        titre(pdf, "Anomalies", 3)
        associees = [
            (identifiant, contenu)
            for identifiant, contenu in anomalies
            if any(identifiant in ligne.get("anomalie_id", "") for ligne in cas_fonction)
        ]
        if associees:
            for identifiant, contenu in associees:
                paragraphe(pdf, f"{identifiant} - {contenu}")
        else:
            paragraphe(pdf, "Aucun rapport d'anomalie associe n'a ete enregistre.")

    titre(pdf, "Synthese des resultats manuels", 2)
    synthese = []
    for fonctionnalite, _, prefixe in PLANS:
        lignes = [ligne for ligne in cas if ligne["ID"].startswith(prefixe + "-")]
        valeurs = [statut_manuel(ligne).upper() for ligne in lignes]
        passes = valeurs.count("PASS")
        echecs = valeurs.count("FAIL")
        connus = passes + echecs
        taux = f"{passes / connus * 100:.1f}%" if connus else A_COMPLETER
        synthese.append([fonctionnalite, str(len(lignes)), str(passes), str(echecs), taux])
    dessiner_tableau(
        pdf,
        ["Fonctionnalite", "Cas", "PASS", "FAIL", "Taux"],
        synthese,
        [72, 22, 22, 22, 52],
    )
    titre(pdf, "Liste des anomalies", 2)
    if anomalies:
        for identifiant, contenu in anomalies:
            paragraphe(pdf, f"{identifiant}: {contenu}")
    else:
        paragraphe(pdf, "Aucune anomalie manuelle ou automatisee documentee.")

    pdf.output(str(RAPPORTS / "rapport_test_manuel.pdf"))


def generer_rapport_groupe(cas: list[dict[str, str]], resultats: dict[str, str], anomalies):
    pdf = nouveau_pdf()
    titre(pdf, "Rapport final de groupe", 1)
    paragraphe(pdf, f"Nom du groupe : {A_COMPLETER}")
    paragraphe(
        pdf,
        "Membres : Mohamed Amine Bchini; Aziz [Nom de famille]; "
        "Hiba [Nom de famille]",
    )
    paragraphe(pdf, f"Site choisi : {SITE}")
    titre(pdf, "Fonctionnalites par etudiant", 2)
    dessiner_tableau(
        pdf,
        ["Etudiant", "Fonctionnalite"],
        [
            [NOMS["LOG"], "Connexion"],
            [NOMS["EXC"], "Gestion des exceptions"],
            [NOMS["TAB"], "Filtres du tableau de cours"],
        ],
        [85, 105],
    )

    titre(pdf, "Comparaison des resultats par cas", 2)
    comparatifs = []
    for ligne in cas:
        manuel = statut_manuel(ligne)
        automatise = resultats.get(ligne["ID"], A_COMPLETER)
        if manuel in ("PASS", "FAIL") and automatise in ("PASS", "FAIL"):
            concordance = "Oui" if manuel == automatise else "Non"
        else:
            concordance = A_COMPLETER
        comparatifs.append([ligne["ID"], manuel, automatise, concordance])
    dessiner_tableau(
        pdf,
        ["ID", "Resultat manuel", "Resultat automatise", "Concordant"],
        comparatifs,
        [28, 48, 62, 52],
    )

    titre(pdf, "Captures des echecs", 2)
    captures = sorted(CAPTURES.glob("*.png"))
    if captures:
        for image in captures:
            if pdf.get_y() > 190:
                pdf.add_page()
            paragraphe(pdf, f"Capture d'echec : {image.relative_to(ROOT).as_posix()}")
            pdf.image(str(image), x=15, w=180, keep_aspect_ratio=True)
            pdf.ln(3)
    else:
        paragraphe(pdf, "Aucune capture d'echec disponible dans captures/.")

    titre(pdf, "Extrait des 30 dernieres lignes du journal", 2)
    journal = RAPPORTS / "log_execution.txt"
    if journal.exists():
        dernieres_lignes = lire_journal().splitlines()[-30:]
        pdf.set_font("Courier", "", 7)
        pdf.set_x(pdf.l_margin)
        for ligne in dernieres_lignes or [""]:
            pdf.multi_cell(
                pdf.epw,
                3.5,
                texte_pdf(ligne),
                new_x="LMARGIN",
                new_y="NEXT",
            )
    else:
        paragraphe(pdf, f"{A_COMPLETER} : le journal d'execution n'existe pas encore.")

    titre(pdf, "Difficultes rencontrees et solutions", 2)
    paragraphe(pdf, f"{A_COMPLETER} par le groupe.")
    titre(pdf, "Conclusion", 2)
    paragraphe(pdf, f"{A_COMPLETER} par le groupe.")
    titre(pdf, "Anomalies documentees", 2)
    if anomalies:
        for identifiant, contenu in anomalies:
            paragraphe(pdf, f"{identifiant}: {contenu}")
    else:
        paragraphe(pdf, "Aucune anomalie documentee dans anomalies/.")

    pdf.output(str(RAPPORTS / "rapport_final_groupe.pdf"))


def preparer_livraison():
    LIVRAISON.mkdir(parents=True, exist_ok=True)
    for nom in ("rapport_test_manuel.pdf", "rapport_final_groupe.pdf"):
        shutil.copy2(RAPPORTS / nom, LIVRAISON / nom)
    for ancien in LIVRAISON.glob("test_etudiant*.py"):
        ancien.unlink()
    dossier_tests = LIVRAISON / "tests"
    dossier_tests.mkdir(exist_ok=True)
    for script in sorted((ROOT / "tests").glob("*.py")):
        shutil.copy2(script, dossier_tests / script.name)
    shutil.copy2(DOCS / "cas_test_manuels.csv", LIVRAISON / "cas_test_manuels.csv")
    dossier_anomalies = LIVRAISON / "anomalies"
    dossier_anomalies.mkdir(exist_ok=True)
    for ancien in dossier_anomalies.glob("ANO-*.md"):
        ancien.unlink()
    for anomalie in ANOMALIES.glob("ANO-*.md"):
        shutil.copy2(anomalie, dossier_anomalies / anomalie.name)


def main():
    RAPPORTS.mkdir(exist_ok=True)
    cas = lire_cas()
    resultats = lire_resultats_auto()
    anomalies = lire_anomalies()
    generer_rapport_manuel(cas, resultats, anomalies)
    generer_rapport_groupe(cas, resultats, anomalies)
    preparer_livraison()
    print("Rapports generes :")
    print(RAPPORTS / "rapport_test_manuel.pdf")
    print(RAPPORTS / "rapport_final_groupe.pdf")
    print("Copies de livraison mises a jour dans", LIVRAISON)


if __name__ == "__main__":
    main()
