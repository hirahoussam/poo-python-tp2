from datetime import datetime
class CompteBancaire:

    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ValueError('Le solde initial ne peut pas être négatif.')
        self._titulaire = titulaire.strip()
        if not self._titulaire:
            raise ValueError('Le titulaire est obligatoire.')
        self.__solde = float(solde_initial)
        self._operations = []

    @property
    def titulaire(self):
        return self._titulaire

    @property
    def solde(self):
        return self.__solde

    @property
    def operations(self):
        return tuple(self._operations)

    def _enregistrer(self, type_operation, montant):
        self._operations.append({'date': datetime.now().isoformat(timespec='seconds'), 'type': type_operation, 'montant': montant, 'solde': self.__solde})

    def deposer(self, montant):
        montant = float(montant)
        if montant <= 0:
            raise ValueError('Le dépôt doit être strictement positif.')
        self.__solde += montant
        self._enregistrer('dépôt', montant)
        return self.__solde

    def retirer(self, montant):
        montant = float(montant)
        if montant <= 0:
            raise ValueError('Le retrait doit être strictement positif.')
        if montant > self.__solde:
            raise ValueError('Solde insuffisant.')
        self.__solde -= montant
        self._enregistrer('retrait', -montant)
        return self.__solde

    def __str__(self):
        return f'Compte de {self.titulaire} : {self.solde:.2f} €'
