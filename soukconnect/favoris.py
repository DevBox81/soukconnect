"""US-34 · Liste de favoris : sans doublon, 50 produits au plus, ordre d'ajout conservé."""

from soukconnect.exceptions import ErreurSoukConnect
from soukconnect.produit import Produit

TAILLE_MAXIMALE = 50


class ListeFavorisPleine(ErreurSoukConnect):
    """La liste contient déjà le maximum de favoris."""


class ListeFavoris:
    def __init__(self) -> None:
        self._par_sku: dict[str, Produit] = {}  # un dict conserve l'ordre d'insertion

    def ajouter(self, produit: Produit) -> bool:
        """True si ajouté, False si déjà présent."""
        if produit.sku in self._par_sku:
            return False
        if len(self._par_sku) >= TAILLE_MAXIMALE:
            raise ListeFavorisPleine(f"Maximum {TAILLE_MAXIMALE} favoris")
        self._par_sku[produit.sku] = produit
        return True

    def retirer(self, produit: Produit) -> None:
        self._par_sku.pop(produit.sku, None)

    def produits(self) -> list[Produit]:
        return list(self._par_sku.values())

    def __contains__(self, produit: object) -> bool:
        return isinstance(produit, Produit) and produit.sku in self._par_sku

    def __len__(self) -> int:
        return len(self._par_sku)
