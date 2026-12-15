from datetime import datetime
from compte_bancaire import CompteBancaire
class CompteEpargne(CompteBancaire):

    def __init__(self, titulaire, solde_initial=0, taux_annuel=0.02):
        super().__init__(titulaire, solde_initial)
        if taux_annuel < 0:
            raise ValueError('Le taux ne peut pas être négatif.')
        self._taux_annuel = float(taux_annuel)

    def calculer_interet(self):
        interet = self.solde * self._taux_annuel
        if interet:
            self.deposer(interet)
        return interet
