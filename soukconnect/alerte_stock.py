"""US-32 · Alerte de stock bas (Observer) : prévenir la coopérative avant la rupture."""

from __future__ import annotations

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """Abonnée à l'événement « commande_payee » : garde la liste des alertes émises."""

    def __init__(self, seuil: int = 5) -> None:
        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        # Le stock a déjà été décrémenté par la réservation : on regarde le stock restant.
        for ligne in commande.lignes:
            produit = ligne.produit
            if not isinstance(produit, ProduitEnStock):
                continue  # un produit numérique ou sur mesure n'a pas de stock à surveiller
            if produit.stock < self.seuil:
                cooperative = produit.cooperative.nom if produit.cooperative else ""
                self.alertes.append(Alerte(cooperative, produit.sku, produit.stock))
