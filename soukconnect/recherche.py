"""US-33 · Recherche par mots-clés : index inversé mot → SKU."""

from __future__ import annotations

from collections import defaultdict

from soukconnect.outils import mots_normalises
from soukconnect.produit import Produit

MOTS_IGNORES = frozenset({"de", "la", "le", "les", "du", "des", "et", "l", "d"})


class IndexTexte:
    def __init__(self) -> None:
        self._produits: dict[str, Produit] = {}
        self._index: defaultdict[str, set[str]] = defaultdict(set)

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit
        for mot in mots_normalises(produit.nom):
            if mot not in MOTS_IGNORES:
                self._index[mot].add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Produits contenant TOUS les mots de la requête, triés par nom."""
        mots = [m for m in mots_normalises(requete) if m not in MOTS_IGNORES]
        if not mots:
            return []
        skus = set.intersection(*(self._index.get(m, set()) for m in mots))
        return sorted((self._produits[s] for s in skus), key=lambda p: p.nom)
