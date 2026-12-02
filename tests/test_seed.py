"""Tests de la base de test (commande seed)."""
from app import create_app
from models import db, User, Seance, Avis


def nouvelle_app():
    return create_app({'TESTING': True, 'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'})


def test_seed_cree_la_base_de_test():
    """12 tuteurs, 6 etudiants, un administrateur ; badges Bronze, Argent et Or representes."""
    app = nouvelle_app()
    with app.app_context():
        r = app.test_cli_runner().invoke(args=['seed'])
        assert r.exit_code == 0
        tuteurs = [u for u in User.query.filter_by(is_admin=False).all() if u.matieres]
        assert len(tuteurs) == 12 and User.query.filter_by(is_admin=True).count() == 1
        assert User.query.count() == 19
        assert {t.badge for t in tuteurs} == {'Bronze', 'Argent', 'Or'}
        # Les trois premiers tuteurs n'ont aucun historique (scenarios de test, documentation).
        assert all(db.session.get(User, i).points == 0 for i in (2, 3, 4))
        assert Seance.query.filter_by(statut='terminee').count() == Avis.query.count()
        # La commande est idempotente : un second appel ne duplique rien.
        app.test_cli_runner().invoke(args=['seed'])
        assert User.query.count() == 19


def test_seed_reset_recree_la_base():
    app = nouvelle_app()
    with app.app_context():
        app.test_cli_runner().invoke(args=['seed'])
        db.session.add(User(nom='Intrus', email='intrus@isi.tn', password_hash='x'))
        db.session.commit()
        assert User.query.count() == 20
        app.test_cli_runner().invoke(args=['seed', '--reset'])
        assert User.query.count() == 19 and User.query.filter_by(email='intrus@isi.tn').first() is None
