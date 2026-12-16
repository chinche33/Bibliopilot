# Bibliopilot

Bibliopilot est un utilitaire de bureau léger développé en Python avec Tkinter pour indexer, filtrer et trier rapidement une collection de livres numériques (`.pdf`, `.epub`, `.mobi`) à partir de la structure des noms de fichiers — sans avoir à lire les métadonnées internes des fichiers PDF.

## Fonctionnalités

- Extraction rapide depuis les noms de fichiers : sépare l'auteur (ou les auteurs) et le titre directement à partir du nom du fichier, sans ouvrir les balises de métadonnées des PDF.
- Exploration récursive des dossiers : parcourt le dossier sélectionné ainsi que tous ses sous-dossiers (`os.walk`) afin de repérer les fichiers `.pdf`, `.epub` et `.mobi`.
- Prise en charge de plusieurs auteurs : affiche jusqu'à 4 auteurs par ouvrage et gère plusieurs formats de nommage :
  - `Nom, I - Titre du livre.pdf` (un auteur avec initiale)
  - `Nom, A&B - Titre du livre.pdf` (co-auteurs partageant le même nom de famille)
  - `Auteur1, A & Auteur2, B - Titre du livre.epub` (plusieurs auteurs distincts)
  - `NomAuteur - Titre du livre.mobi` (auteur sans initiale)
  - `Titre du livre.pdf` (fichier sans séparateur d'auteur : traité comme titre seul)
- Filtrage par mot-clé : filtre la liste affichée selon un mot-clé présent dans le titre ou les auteurs (touche Entrée ou bouton Rechercher).
- Tri par titre : un clic sur l'en-tête Titre du livre trie les résultats par ordre alphabétique de titre.

## Prérequis

- `Python 3.x`
- Tkinter (inclus avec les installations standard de Python sous Windows et macOS ; sur certaines distributions Linux, installez-le via `sudo apt install python3-tk`)
- Aucune bibliothèque externe à installer : le projet n'utilise que la bibliothèque standard (`tkinter`, `os`).

## Structure du projet

- `main.py` : interface graphique principale Tkinter (tableau Treeview) — adaptez ce nom si votre fichier principal porte un autre nom.
- `scan_livres.py` : parcours récursif des dossiers et analyse des noms de fichiers.
- `README.md` : documentation du projet.

## Utilisation

- Téléchargez le projet.
- Lancez l'application :
  `python main.py`
- Cliquez sur Choisir un dossier pour sélectionner le répertoire contenant vos livres.
- Saisissez un mot-clé dans Recherche pour filtrer les résultats, ou cliquez sur Titre du livre pour trier la liste.

## /!\ Convention de nommage conseillée /!\ 

Pour que l'extraction fonctionne, séparez les auteurs du titre par `" - "` et les différents auteurs par `" & "` :

- `Nom, Initiale - Titre du livre.pdf`
- `Auteur1, A & Auteur2, B - Titre du livre.epub`
- `NomCommun, A&B - Titre du livre.mobi`