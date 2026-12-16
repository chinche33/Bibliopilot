import os

def extraire_metadonnees(nom_fichier):
    nom_sans_ext = os.path.splitext(nom_fichier)[0]

    if " - " not in nom_sans_ext:
        return {"titre": nom_sans_ext.strip(), "auteurs": []}

    partie_auteurs, titre = nom_sans_ext.split(" - ", 1)
    auteurs = []

    blocs = [b.strip() for b in partie_auteurs.split(" & ")]
    for bloc in blocs:
        if ", " in bloc and "&" in bloc:
            # Cas : Nom, A&B → couple avec nom partagé
            nom, ini_bloc = bloc.split(", ", 1)
            initiales = ini_bloc.split("&")
            for ini in initiales:
                auteurs.append({"nom": nom.strip(), "initiales": ini.strip()})
        elif ", " in bloc:
            # Cas : Nom, A → auteur seul ou nom distinct
            nom, ini = bloc.split(", ", 1)
            auteurs.append({"nom": nom.strip(), "initiales": ini.strip()})
        else:
            # Cas : juste un nom, pas d'initiales
            auteurs.append({"nom": bloc.strip(), "initiales": ""})

    return {
        "titre": titre.strip(),
        "auteurs": auteurs
    }

def scanner_dossier(dossier):
    """
    Cette fonction explore récursivement le dossier donné
    et retourne une liste de livres avec leurs métadonnées.
    """
    resultats = []

    for root, _, fichiers in os.walk(dossier):
        for fichier in fichiers:
            if fichier.lower().endswith((".pdf", ".epub", ".mobi")):
                info = extraire_metadonnees(fichier)
                info["chemin"] = os.path.join(root, fichier)
                resultats.append(info)

    return resultats
