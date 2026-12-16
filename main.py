import tkinter as tk
from tkinter import ttk, filedialog
from scan_livres import scanner_dossier

def afficher_resultats(table, livres):
    for row in table.get_children():
        table.delete(row)

    for livre in livres:
        titre = livre["titre"]

        # Extraire jusqu'à 4 auteurs
        auteurs_formats = []
        for i in range(4):
            if i < len(livre["auteurs"]):
                a = livre["auteurs"][i]
                auteurs_formats.append(f'{a["nom"]}, {a["initiales"]}')
            else:
                auteurs_formats.append("")

        table.insert("", tk.END, values=(titre, *auteurs_formats))

def filtrer_resultats(table, livres, mot_cle):
    mot_cle = mot_cle.lower().strip()
    livres_filtres = []

    for livre in livres:
        texte = livre["titre"].lower()
        texte += " " + " ".join(
            f'{a["nom"]}, {a["initiales"]}'.lower() for a in livre["auteurs"]
        )
        if mot_cle in texte:
            livres_filtres.append(livre)

    afficher_resultats(table, livres_filtres)

def trier_par_titre(table, livres, reverse=False):
    livres_trie = sorted(livres, key=lambda x: x["titre"].lower(), reverse=reverse)
    afficher_resultats(table, livres_trie)

def lancer_interface():
    root = tk.Tk()
    root.title("📚 Bibliopilot")
    root.geometry("980x600")

    livres = []

    # Barre recherche + boutons
    frame_recherche = tk.Frame(root)
    frame_recherche.pack(pady=10)

    tk.Label(frame_recherche, text="🔍 Recherche :").pack(side="left", padx=(5, 0))
    champ = tk.Entry(frame_recherche, width=50)
    champ.pack(side="left", padx=5)

    def lancer_recherche(*_):
        mot = champ.get()
        filtrer_resultats(table, livres, mot)

    champ.bind("<Return>", lancer_recherche)
    tk.Button(frame_recherche, text="Rechercher", command=lancer_recherche).pack(side="left", padx=5)
    tk.Button(root, text="📁 Choisir un dossier", command=lambda: choisir_dossier()).pack()

    # Tableau + scrollbar dans un frame
    frame_tableau = tk.Frame(root)
    frame_tableau.pack(expand=True, fill="both", padx=10, pady=10)

    colonnes = ("titre", "auteur1", "auteur2", "auteur3", "auteur4")
    table = ttk.Treeview(frame_tableau, columns=colonnes, show="headings")

    table.heading("titre", text="Titre du livre", command=lambda: trier_par_titre(table, livres))
    table.heading("auteur1", text="Auteur 1")
    table.heading("auteur2", text="Auteur 2")
    table.heading("auteur3", text="Auteur 3")
    table.heading("auteur4", text="Auteur 4")

    for col in colonnes:
        table.column(col, width=180 if col != "titre" else 320)

    scrollbar = ttk.Scrollbar(frame_tableau, orient="vertical", command=table.yview)
    table.configure(yscroll=scrollbar.set)

    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def choisir_dossier():
        dossier = filedialog.askdirectory()
        if dossier:
            nonlocal livres
            livres = scanner_dossier(dossier)
            afficher_resultats(table, livres)

    root.mainloop()

if __name__ == "__main__":
    lancer_interface()
