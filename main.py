from datetime import datetime
import uuid

from compte_bancaire import CompteBancaire
from compte_epargne import CompteEpargne

def main():
    compte = CompteBancaire('Amina Saidi', 1000)
    compte.deposer(250)
    compte.retirer(75)
    print(compte)
    print('Historique:')
    for operation in compte.operations:
        print(operation)
    epargne = CompteEpargne('Youssef Belkhou', 2000, 0.03)
    print(f'Intérêt annuel: {epargne.calculer_interet():.2f} €')
    print(epargne)

if __name__ == "__main__":
    main()
