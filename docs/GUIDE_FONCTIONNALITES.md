# Guide de la plateforme ijaTaalem

Ce guide explique tout ce que contient la plateforme après la refonte : les rôles, chaque page, les règles appliquées, la base de test et les choix de design.

## 1. Vue d'ensemble

ijaTaalem met en relation des **apprenants** et des **tuteurs**, tous étudiants de l'ISI. Un apprenant cherche un tuteur par matière et par créneau, demande une séance, puis note l'aide reçue. Un tuteur déclare ses matières et ses disponibilités, répond aux demandes et gagne des points et des badges.

La refonte change l'interface (design inspiré de Learnify : couleur turquoise, cartes arrondies, sections de page d'accueil) et ajoute une base de test. **La logique métier est inchangée** : mêmes règles de gestion (RG-01 à RG-10), même modèle de données, mêmes routes. Le paiement n'est pas inclus.

## 2. Les quatre rôles

| Rôle | Ce qu'il peut faire |
|---|---|
| Visiteur (non connecté) | Voir l'accueil, parcourir les matières et les tuteurs, utiliser l'aide rapide, s'inscrire, se connecter |
| Apprenant (connecté) | Tout ce que fait le visiteur, plus : demander une séance, suivre et annuler ses demandes, noter un tuteur |
| Tuteur | Un apprenant qui a coché au moins une matière : il gère ses disponibilités, répond aux demandes, termine les séances, suit ses points et son badge |
| Administrateur | Gérer les matières (ajouter, supprimer) et supprimer des comptes |

Un même compte est à la fois apprenant et tuteur dès qu'une matière est cochée dans son profil.

## 3. Les pages

**Accueil.** Bandeau avec le slogan, deux boutons et le nombre de tuteurs. À droite, la carte **Aide rapide** : matière, date, heure de début et de fin. Ensuite : quatre statistiques (tuteurs, matières, séances réalisées, note moyenne), les quatre avantages, la grille des **matières** (chaque carte mène aux tuteurs de la matière), les quatre étapes du fonctionnement, les six **meilleurs tuteurs**, les trois derniers **avis** commentés, un appel à l'inscription et le pied de page. Toutes les statistiques viennent de la base.

**Inscription et connexion.** Page en deux colonnes. L'inscription demande nom, e-mail et mot de passe (6 caractères minimum). L'e-mail doit être unique. Le mot de passe est haché (scrypt). La connexion renvoie l'administrateur vers l'administration et les autres vers leur espace.

**Tuteurs.** Filtres : matière, date, heure de début et de fin. Sans date et heures, la page liste les tuteurs de la matière (ou tous), triés par points. Avec une date et des heures, c'est l'**aide rapide** : seuls les tuteurs qui enseignent la matière, ont une disponibilité couvrant tout le créneau et n'ont pas déjà une séance acceptée qui le chevauche sont proposés. Chaque carte montre l'initiale, le nom, le badge, les points, la note moyenne, la présentation, les matières, les disponibilités et le formulaire **Demander une séance**. L'utilisateur connecté n'apparaît jamais dans la liste.

**Mon espace.** Trois indicateurs (points, badge, note moyenne). **Mes demandes** : chaque séance demandée avec son statut ; bouton *Annuler* tant qu'elle est en attente ou acceptée ; formulaire de **note** (1 à 5 et commentaire) quand elle est terminée. **Demandes reçues** : pour le tuteur, boutons *Accepter* et *Refuser* sur une demande en attente, puis *Marquer terminée* après la rencontre. **Mon profil de tuteur** : cases des matières, présentation de 200 caractères, disponibilités hebdomadaires (ajout et suppression).

**Administration** (réservée à l'administrateur, erreur 403 pour les autres). Liste des matières avec nombre de tuteurs, ajout et suppression (refusée si une séance utilise la matière). Liste des comptes étudiants avec suppression après confirmation (les séances du compte disparaissent avec lui).

## 4. Cycle d'une séance

en attente → acceptée → terminée, avec deux sorties : refusée (par le tuteur, depuis « en attente ») et annulée (par l'apprenant, depuis « en attente » ou « acceptée »). Une transition hors de ce schéma est refusée.

## 5. Points et badges

Chaque séance terminée rapporte **5 points** au tuteur, plus la **note** reçue (1 à 5). Les points sont recalculés à chaque affichage. Badge : **Bronze** de 0 à 9 points, **Argent** de 10 à 29, **Or** à partir de 30.

## 6. Base de test

La commande `flask --app app seed` crée : 1 administrateur, 10 matières, 12 tuteurs, 6 étudiants, 16 séances terminées avec avis, et 4 demandes à venir (2 en attente, 2 acceptées). `seed --reset` recrée tout. Mots de passe : `admin123` pour l'administrateur, `motdepasse` pour les autres comptes (étudiants : `etudiant1@isi.tn` à `etudiant6@isi.tn`).

| Tuteur | E-mail | Matières | Points | Badge | Note moy. |
|---|---|---|---|---|---|
| Sarra Ben Ali | `tuteur1@isi.tn` | Algorithmique, Bases de données | 0 | Bronze | - |
| Mehdi Trabelsi | `tuteur2@isi.tn` | Java, Génie logiciel | 0 | Bronze | - |
| Yasmine Gharbi | `tuteur3@isi.tn` | Mathématiques, Réseaux | 0 | Bronze | - |
| Amine Jlassi | `tuteur4@isi.tn` | Algorithmique, Java, Structures de données | 39 | Or | 4.8 |
| Ons Mejri | `tuteur5@isi.tn` | Bases de données, Probabilités et statistiques | 19 | Argent | 4.5 |
| Rania Khelifi | `tuteur6@isi.tn` | Génie logiciel, Développement web | 30 | Or | 5.0 |
| Walid Hamdi | `tuteur7@isi.tn` | Réseaux, Systèmes d'exploitation | 9 | Bronze | 4.0 |
| Ines Bouazizi | `tuteur8@isi.tn` | Mathématiques, Probabilités et statistiques | 20 | Argent | 5.0 |
| Houssem Sassi | `tuteur9@isi.tn` | Java, Structures de données | 10 | Argent | 5.0 |
| Nour Chebbi | `tuteur10@isi.tn` | Algorithmique, Mathématiques | 0 | Bronze | - |
| Fares Ayari | `tuteur11@isi.tn` | Bases de données, Réseaux, Systèmes d'exploitation | 8 | Bronze | 3.0 |
| Mariem Dridi | `tuteur12@isi.tn` | Génie logiciel, Développement web | 19 | Argent | 4.5 |

Les trois premiers tuteurs n'ont volontairement aucun historique : ils servent aux scénarios de test et à la documentation. Les neuf autres ont des séances et des avis, ce qui donne des badges Bronze, Argent et Or. Les étudiants `etudiant1` à `etudiant3` ont des demandes en attente ou acceptées, pratiques pour tester les boutons du tuteur.

Ces données sont fictives et publiques : ne pas les utiliser en production.

## 7. Design et inspiration de Learnify

Repris comme **inspiration de structure et de couleur** (aucun texte ni aucune image copiés) : couleur principale turquoise ; barre de navigation fixe avec liens et boutons Connexion / Inscription ; bandeau d'accueil avec preuve sociale (avatars et nombre de tuteurs) ; statistiques ; cartes « pourquoi nous choisir » ; grille de matières ; section « équipe » (ici les meilleurs tuteurs) ; avis d'étudiants ; appel à l'action ; pied de page sombre. L'interface s'adapte aux téléphones (menu repliable, pas de défilement horizontal à 375 px).

**Volontairement non inclus** : paiement et offres payantes, calendrier de cours, cours en ligne et enregistrements, page de contact, changement de langue. Ils ne correspondent pas aux fonctionnalités d'ijaTaalem.

## 8. Ce qui reste identique

Le modèle de données (six tables), les règles de gestion, les routes, les mesures de sécurité (mots de passe hachés, contrôle d'accès par rôle) et leurs limites : pas de protection CSRF, pas de limitation des tentatives de connexion, durée des séances et disponibilités non contrôlées à la demande, appartenance à l'ISI non vérifiée.

## 9. Lancer et tester

```bash
pip install -r requirements.txt
flask --app app seed
flask --app app run --debug
pytest -v
```
