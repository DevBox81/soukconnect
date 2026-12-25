"""Tests du bus d'événements (pattern Observer)."""

from soukconnect.evenements import Evenements


def test_un_abonne_recoit_l_evenement_publie():
    bus, recus = Evenements(), []
    bus.abonner("commande_payee", recus.append)
    bus.publier("commande_payee", "SC-1001")
    assert recus == ["SC-1001"]


def test_plusieurs_abonnes_recoivent_le_meme_evenement():
    bus, recus = Evenements(), []
    bus.abonner("commande_payee", lambda c: recus.append(("stock", c)))
    bus.abonner("commande_payee", lambda c: recus.append(("email", c)))
    bus.publier("commande_payee", "SC-1001")
    assert recus == [("stock", "SC-1001"), ("email", "SC-1001")]


def test_publier_sans_abonne_ne_fait_rien():
    bus = Evenements()
    bus.publier("evenement_inconnu", "rien")  # ne lève aucune exception


def test_un_abonne_ne_recoit_que_son_evenement():
    bus, recus = Evenements(), []
    bus.abonner("commande_payee", recus.append)
    bus.publier("commande_expediee", "SC-1001")
    assert recus == []
