#!/usr/bin/env python3
"""Contrôle qualité du dépôt : liens, ancres, tableaux, structure et périmètre IOS.

Usage : python3 outils/verifier-liens.py
"""
import pathlib
import re
import sys
from urllib.parse import unquote

RACINE = pathlib.Path(__file__).resolve().parent.parent
LIEN_RE = re.compile(r'(?<!!)\[[^\]]+\]\(([^)]+)\)')
TITRE_RE = re.compile(r'^#{1,6}\s+(.+?)\s*#*\s*$', re.MULTILINE)

FICHIERS_CHAPITRE = [
    'README.md',
    'cours/concepts.md',
    'cours/fonctionnement.md',
    'cours/schemas/diagrammes.md',
    'labs/TP-01/README.md',
    'labs/TP-01/topology.md',
    'labs/TP-01/addressing.md',
    'labs/TP-01/configurations/running-config.txt',
    'exercices/questions.md',
    'exercices/corrections.md',
    'evaluation/evaluation.md',
    'ressources/references.md',
]

COMMANDES_INTERDITES = [
    r'\bsudo\b', r'/etc/', r'\bsystemctl\b', r'\btcpdump\b',
    r'\bnft\s+', r'\bwg-quick\b', r'\bpython3?\b', r'\bansible\b',
    r'\bGNS3\b', r'\bEVE-NG\b',
]


def slug(titre):
    s = titre.strip().lower()
    s = re.sub(r'`([^`]*)`', r'\1', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'[^\w\s\-àâçéèêëîïôûùüÿœæ]', '', s, flags=re.UNICODE)
    return s.replace(' ', '-')


def verifier_liens(erreurs):
    fichiers = sorted(RACINE.rglob('*.md'))
    for chemin in fichiers:
        texte = chemin.read_text(encoding='utf-8')
        ancres = {slug(t) for t in TITRE_RE.findall(texte)}
        for correspondance in LIEN_RE.finditer(texte):
            cible_brute = unquote(correspondance.group(1))
            cible, _, ancre = cible_brute.partition('#')
            cible = cible.strip()
            if not cible:
                if ancre and ancre not in ancres:
                    erreurs.append(
                        f'{chemin.relative_to(RACINE)} : ancre #{ancre} introuvable'
                    )
                continue
            if cible.startswith(('http://', 'https://', 'mailto:')):
                continue
            destination = (chemin.parent / cible).resolve()
            if not destination.exists():
                erreurs.append(
                    f'{chemin.relative_to(RACINE)} : lien cassé -> {cible}'
                )
                continue
            if ancre and destination.suffix == '.md':
                titres = {slug(t) for t in TITRE_RE.findall(
                    destination.read_text(encoding='utf-8'))}
                if ancre not in titres:
                    erreurs.append(
                        f'{chemin.relative_to(RACINE)} : ancre #{ancre} absente de {cible}'
                    )
    return len(fichiers)


def verifier_tableaux(erreurs):
    for chemin in sorted(RACINE.rglob('*.md')):
        en_code = False
        for numero, ligne in enumerate(chemin.read_text(encoding='utf-8').splitlines(), 1):
            if ligne.lstrip().startswith('```'):
                en_code = not en_code
                continue
            if en_code or not ligne.strip().startswith('|'):
                continue
            ligne_propre = re.sub(r'\\\|', '', ligne.strip())
            if re.match(r'^\|[\s:|-]+\|$', ligne_propre):
                continue
            cellules = ligne_propre.strip('|').split('|')
            if any(not cellule.strip() for cellule in cellules):
                erreurs.append(
                    f'{chemin.relative_to(RACINE)}:{numero} : cellule vide '
                    '(pipe non échappé ?)'
                )


def verifier_structure(erreurs):
    dossier = RACINE / 'chapitres'
    chapitres = sorted(dossier.glob('chapitre-*')) if dossier.exists() else []
    if len(chapitres) != 30:
        erreurs.append(f'{len(chapitres)} chapitres trouvés, 30 attendus')
    for chapitre in chapitres:
        for relatif in FICHIERS_CHAPITRE:
            if not (chapitre / relatif).is_file():
                erreurs.append(f'{chapitre.relative_to(RACINE)} : fichier manquant {relatif}')


def verifier_perimetre(erreurs):
    for dossier in ('chapitres', 'projets'):
        base = RACINE / dossier
        if not base.exists():
            continue
        for chemin in base.rglob('*.md'):
            texte = chemin.read_text(encoding='utf-8')
            for motif in COMMANDES_INTERDITES:
                if re.search(motif, texte, flags=re.IGNORECASE):
                    erreurs.append(
                        f'{chemin.relative_to(RACINE)} : référence hors périmètre « {motif} »'
                    )


def main():
    erreurs = []
    nb_fichiers = verifier_liens(erreurs)
    verifier_tableaux(erreurs)
    verifier_structure(erreurs)
    verifier_perimetre(erreurs)
    if erreurs:
        print(f'{len(erreurs)} problème(s) :')
        for erreur in erreurs:
            print(' -', erreur)
        return 1
    print(f'OK : {nb_fichiers} fichiers Markdown, liens/ancres/tableaux valides, '
          '30 chapitres complets, périmètre Cisco IOS respecté.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
