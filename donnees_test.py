"""Base de donnees de test : matieres, tuteurs, etudiants, historique de seances et avis.

Les trois premiers tuteurs (Sarra, Mehdi, Yasmine) n'ont aucun historique : ils servent aux scenarios
de test fonctionnels et a la documentation. Les neuf suivants ont des seances terminees et des avis,
ce qui donne des points et des badges Bronze, Argent et Or.
"""
from datetime import date, time, timedelta

from models import db, User, Matiere, Disponibilite, Seance, Avis

MATIERES = [
    ('Algorithmique', '🧠'), ('Bases de données', '🗄️'), ('Java', '☕'), ('Mathématiques', '📐'),
    ('Réseaux', '🌐'), ('Génie logiciel', '🛠️'), ("Systèmes d'exploitation", '🖥️'),
    ('Probabilités et statistiques', '📊'), ('Développement web', '🌍'), ('Structures de données', '🧱'),
]

LUN, MAR, MER, JEU, VEN, SAM = 0, 1, 2, 3, 4, 5
# (nom, indices des matieres, presentation, disponibilites (jour, debut, fin), historique (note, avis, matiere, il y a n semaines))
TUTEURS = [
    ('Sarra Ben Ali', [0, 1], "L2-CS à l'ISI. J'explique les jointures SQL et la complexité avec des exemples simples.",
     [(LUN, 14, 18), (MER, 14, 18), (VEN, 14, 18)], []),
    ('Mehdi Trabelsi', [2, 5], "L2-CS à l'ISI. Java et UML : je prépare des exercices corrigés.",
     [(LUN, 14, 18), (MER, 14, 18), (VEN, 14, 18)], []),
    ('Yasmine Gharbi', [3, 4], "L2-CS à l'ISI. Mathématiques pour l'informatique et bases des réseaux.",
     [(LUN, 14, 18), (MER, 14, 18), (VEN, 14, 18)], []),
    ('Amine Jlassi', [0, 9, 2], "L3-CS à l'ISI. Récursivité, listes, arbres : on s'entraîne sur des sujets d'examen.",
     [(MAR, 16, 20), (JEU, 16, 20), (SAM, 9, 12)],
     [(5, "Très clair sur la récursivité, j'ai enfin compris.", 0, 2), (5, "Exercices bien choisis, merci !", 9, 3),
      (4, "Bonne séance, un peu rapide sur la fin.", 0, 5), (5, "Patient et précis.", 2, 6)]),
    ('Ons Mejri', [1, 7], "L3-CS à l'ISI. SQL, modèle relationnel et probabilités.",
     [(LUN, 10, 13), (MAR, 10, 13), (JEU, 14, 18)],
     [(5, "Les jointures n'ont plus de secret pour moi.", 1, 1), (4, "Très utile avant le contrôle.", 7, 4)]),
    ('Rania Khelifi', [8, 5], "L3-CS à l'ISI. HTML, CSS, JavaScript et gestion de projet avec Git.",
     [(MER, 9, 13), (VEN, 14, 18), (SAM, 10, 13)],
     [(5, "Super pour comprendre Git et les branches.", 5, 1), (5, "Mon site fonctionne grâce à elle !", 8, 2),
      (5, "Explications limpides.", 8, 7)]),
    ('Walid Hamdi', [4, 6], "L3-CS à l'ISI. Modèle OSI, adressage IP, processus et ordonnancement.",
     [(MAR, 14, 18), (JEU, 14, 18)], [(4, "Bon rappel sur l'adressage IP.", 4, 3)]),
    ('Ines Bouazizi', [3, 7], "L2-CS à l'ISI. Algèbre linéaire et probabilités, avec beaucoup d'exercices.",
     [(LUN, 16, 19), (MER, 16, 19), (SAM, 10, 13)],
     [(5, "Très pédagogue en algèbre.", 3, 2), (5, "J'ai compris les lois de probabilité.", 7, 5)]),
    ('Houssem Sassi', [2, 9], "L3-CS à l'ISI. Programmation orientée objet en Java, collections et tests unitaires.",
     [(MAR, 18, 20), (VEN, 18, 20), (SAM, 14, 17)], [(5, "Clair sur l'héritage et les interfaces.", 2, 4)]),
    ('Nour Chebbi', [0, 3], "L2-CS à l'ISI. Algorithmique de base et suites numériques.",
     [(LUN, 9, 12), (JEU, 9, 12)], []),
    ('Fares Ayari', [6, 4, 1], "L3-CS à l'ISI. Linux, scripts shell et bases de données.",
     [(MER, 10, 13), (VEN, 10, 13)], [(3, "Correct, mais j'aurais aimé plus d'exemples.", 6, 8)]),
    ('Mariem Dridi', [5, 8], "L3-CS à l'ISI. UML, cas d'utilisation et diagrammes de séquence.",
     [(MAR, 14, 18), (JEU, 10, 13)],
     [(5, "M'a aidée à rédiger mon cahier des charges.", 5, 2), (4, "Bonne méthode pour les diagrammes.", 5, 6)]),
]

ETUDIANTS = ['Eya Mansouri', 'Karim Zouari', 'Aya Ben Salah', 'Oussama Rekik', 'Malek Triki', 'Sirine Kefi']

# Demandes a venir : (indice etudiant, nom du tuteur, matiere, dans n jours, debut, fin, statut, message)
A_VENIR = [
    (0, 'Amine Jlassi', 0, 2, 16, 17, 'en_attente', "Je bloque sur la récursivité terminale."),
    (0, 'Ons Mejri', 1, 3, 10, 11, 'acceptee', "Révision des jointures avant le TP."),
    (1, 'Rania Khelifi', 8, 4, 14, 15, 'en_attente', "Aide pour mettre un projet sur GitHub."),
    (2, 'Amine Jlassi', 2, 5, 17, 18, 'acceptee', "Revoir l'héritage et les interfaces."),
]


def charger_donnees():
    """Cree les donnees de test. Retourne un resume sous forme de dictionnaire."""
    matieres = [Matiere(nom=n, icone=i) for n, i in MATIERES]
    db.session.add_all(matieres)
    admin = User(nom='Admin ISI', email='admin@isi.tn', is_admin=True)
    admin.set_password('admin123')
    db.session.add(admin)

    etudiants = []
    for i, nom in enumerate(ETUDIANTS, start=1):
        e = User(nom=nom, email=f'etudiant{i}@isi.tn', bio='')
        e.set_password('motdepasse')
        etudiants.append(e)
    tuteurs = {}
    for i, (nom, subs, bio, dispos, _) in enumerate(TUTEURS, start=1):
        t = User(nom=nom, email=f'tuteur{i}@isi.tn', bio=bio)
        t.set_password('motdepasse')
        t.matieres = [matieres[j] for j in subs]
        t.disponibilites = [Disponibilite(jour_semaine=j, debut=time(d), fin=time(f)) for j, d, f in dispos]
        tuteurs[nom] = t
    # les tuteurs sont ajoutes avant les etudiants : leurs identifiants restent 2 a 13
    db.session.add_all(tuteurs.values())
    db.session.add_all(etudiants)
    db.session.flush()

    aujourdhui = date.today()
    n_hist = 0
    for k, (nom, _, _, _, historique) in enumerate(TUTEURS):
        for h, (note, commentaire, m, semaines) in enumerate(historique):
            s = Seance(apprenant=etudiants[(k + h) % len(etudiants)], tuteur=tuteurs[nom], matiere=matieres[m],
                       jour=aujourdhui - timedelta(weeks=semaines), debut=time(15), fin=time(16),
                       message='Séance de révision.', statut='terminee')
            s.avis = Avis(note=note, commentaire=commentaire)
            db.session.add(s)
            n_hist += 1
    for e, nom, m, jours, d, f, statut, message in A_VENIR:
        db.session.add(Seance(apprenant=etudiants[e], tuteur=tuteurs[nom], matiere=matieres[m],
                              jour=aujourdhui + timedelta(days=jours), debut=time(d), fin=time(f),
                              message=message, statut=statut))
    db.session.commit()
    return {'matieres': len(matieres), 'tuteurs': len(tuteurs), 'etudiants': len(etudiants),
            'seances_terminees': n_hist, 'demandes_a_venir': len(A_VENIR)}
