class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        # Attribut protege pour le nom du proprietaire
        self._titulaire = titulaire
        # Attribut prive pour empecher la modification directe
        self.__solde = 0
        # Historique des operations effectuees sur le compte
        self._operations = []

        if solde_initial >= 0:
            self.__solde = solde_initial
        else:
            print("Le solde initial ne peut pas etre negatif, mis a 0.")

    @property
    def solde(self):
        # Propriete en lecture seule pour consulter le solde
        return self.__solde

    def deposer(self, montant):
        # Verification que le montant depose est strictement positif
        if montant > 0:
            self.__solde += montant
            self._operations.append(f"Depot : +{montant} EUR")
        else:
            print("Erreur : le montant du depot doit etre positif.")

    def retirer(self, montant):
        # Verification de la validite du montant et du solde disponible
        if montant <= 0:
            print("Erreur : le montant du retrait doit etre positif.")
        elif montant > self.__solde:
            print("Erreur : solde insuffisant pour ce retrait.")
        else:
            self.__solde -= montant
            self._operations.append(f"Retrait : -{montant} EUR")

    def afficher_historique(self):
        # Affiche la liste de toutes les transactions enregistrees
        if not self._operations:
            print("Aucune operation enregistree.")
        else:
            for operation in self._operations:
                print(operation)

    def __str__(self):
        # Representation textuelle du compte
        return f"Compte de {self._titulaire} | Solde actuel : {self.solde} EUR"


if __name__ == "__main__":
    # Creation d'un compte et test des methodes
    mon_compte = CompteBancaire("Sara", 1000)
    mon_compte.deposer(350)
    mon_compte.retirer(200)

    print(mon_compte)
    print("Consultation du solde :", mon_compte.solde)
    mon_compte.afficher_historique()

    # Test de protection : cette ligne doit declencher une AttributeError
    mon_compte.solde = 9999