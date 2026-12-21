"""Codes promo : une remise en pourcentage, avec expiration et montant minimum."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir

MOTIF_CODE = re.compile(r"^[A-Z0-9]{4,20}$")


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self) -> None:
        normalise = self.code.strip().upper()
        if not MOTIF_CODE.match(normalise):
            raise ValueError(f"Code promo mal formé : {self.code!r}")
        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Le pourcentage doit être compris entre 1 et 50")
        # Dataclass figée : on ne peut pas faire self.code = ..., on passe par object.__setattr__
        object.__setattr__(self, "code", normalise)

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Montant de la remise, arrondi au centime.

        Lève CodePromoInvalide si le code est expiré ou si le minimum n'est pas atteint.
        """
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide(f"Le code {self.code} est expiré")
        if sous_total < self.montant_minimum:
            raise CodePromoInvalide(
                f"Le code {self.code} exige un montant minimum de {self.montant_minimum} DH"
            )
        return arrondir(sous_total * self.pourcentage / 100)


class RemiseCodePromo:
    """Adaptateur : un code promo utilisable comme politique de remise de Commande (Strategy)."""

    def __init__(self, code: CodePromo, aujourd_hui: date):
        self._code = code
        self._aujourd_hui = aujourd_hui

    def appliquer(self, montant: Decimal) -> Decimal:
        return arrondir(montant - self._code.remise(montant, self._aujourd_hui))
