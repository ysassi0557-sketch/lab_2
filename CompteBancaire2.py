from datetime import datetime


class CompteBancaire:
    # Compteur de classe pour generer un identifiant unique par compte
    _compteur_id = 1

    def __init__(self, montant_depart=0.0):
        self.id_compte = f"CPT-{CompteBancaire._compteur_id:03d}"
        CompteBancaire._compteur_id += 1

        # Attribut prive pour proteger le solde
        self.__solde = 0.0
        # Liste pour sauvegarder le releve avec date et heure
        self._releve = []

        if montant_depart >= 0:
            self.__solde = float(montant_depart)
        else:
            print("Montant initial invalide, solde fixe a 0.0.")

    def _enregistrer_operation(self, type_op, montant):
        # Ajoute une ligne horodatee dans le releve du compte
        horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._releve.append(f"[{horodatage}] {type_op} : {montant:.2f} EUR")

    def deposer(self, montant):
        # Ajoute un montant positif au solde
        if montant > 0:
            self.__solde += montant
            self._enregistrer_operation("Depot", montant)
            return True
        print("Erreur : le montant a deposer doit etre superieur a 0.")
        return False

    def retirer(self, montant):
        # Retire un montant si le solde est suffisant
        if montant <= 0:
            print("Erreur : le montant a retirer doit etre superieur a 0.")
            return False
        if montant > self.__solde:
            print("Erreur : fonds insuffisants.")
            return False

        self.__solde -= montant
        self._enregistrer_operation("Retrait", montant)
        return True

    def get_solde(self):
        # Retourne le solde actuel en lecture seule
        return self.__solde

    def afficher_releve(self):
        # Affiche l'historique des operations du compte
        print(f"--- Releve du compte {self.id_compte} ---")
        if not self._releve:
            print("Aucune transaction enregistree.")
        else:
            for ligne in self._releve:
                print(ligne)


class Client:
    def __init__(self, nom, solde_initial=0.0):
        # Attribut nom et liste de comptes (relation de composition)
        self.nom = nom
        self.comptes = []
        # Creation automatique d'un premier compte pour le client
        self.ouvrir_compte(solde_initial)

    def ouvrir_compte(self, solde_initial=0.0):
        # Cree et associe un nouveau compte au client
        nouveau_compte = CompteBancaire(solde_initial)
        self.comptes.append(nouveau_compte)
        return nouveau_compte

    def afficher(self):
        # Affiche le nom du client et le solde de chacun de ses comptes
        print(f"Client : {self.nom}")
        for compte in self.comptes:
            print(f"  - Compte {compte.id_compte} | Solde : {compte.get_solde():.2f} EUR")


if __name__ == "__main__":
    # Creation d'un client avec un premier compte
    client_1 = Client("Amine", 100.0)

    # Operations sur le compte principal (index 0)
    compte_principal = client_1.comptes[0]
    compte_principal.deposer(450)
    compte_principal.retirer(120)

    # Ouverture d'un deuxieme compte pour le meme client
    compte_epargne = client_1.ouvrir_compte(1000.0)
    compte_epargne.deposer(250)

    # Affichage des infos du client et du releve
    client_1.afficher()
    compte_principal.afficher_releve()