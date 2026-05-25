
"""
server_docs.py

Serveur Pyro5 exposant un service distant de gestion de documents.
"""

import Pyro5.api


@Pyro5.api.expose
class DocumentService:
    """
    Service distant permettant de consulter des documents.
    """

    def __init__(self):
        """
        Initialise une base de documents simulée.
        """
        self.documents = {
            "doc_001": "Contenu du document 001",
            "doc_002": "Contenu du document 002",
            "doc_003": "Contenu du document 003",
        }

    def list_documents(self):
        """
        Retourne la liste des identifiants de documents.

        Returns:
            list[str]: liste des IDs disponibles.
        """
        print("[SERVER] Appel reçu : list_documents()")
        return list(self.documents.keys())

    def get_document_content(self, doc_id):
        """
        Retourne le contenu d'un document.

        Args:
            doc_id (str): identifiant du document.

        Returns:
            str: contenu du document.

        Raises:
            KeyError: si le document n'existe pas.
        """
        print(f"[SERVER] Appel reçu : get_document_content('{doc_id}')")

        if doc_id not in self.documents:
            raise KeyError(f"Document introuvable : {doc_id}")

        return self.documents[doc_id]


def main():
    """
    Démarre le serveur Pyro5 et enregistre le service
    dans le Name Server.
    """

    # Utilisation du sérialiseur serpent
    Pyro5.config.SERIALIZER = "serpent"

    # Localisation du Name Server
    ns = Pyro5.api.locate_ns()

    # Création du daemon
    daemon = Pyro5.api.Daemon()

    # Instanciation du service
    service = DocumentService()

    # Enregistrement du service auprès du daemon
    uri = daemon.register(service)

    # Enregistrement dans le Name Server
    ns.register("document.service", uri)

    print("[SERVER] Service enregistré.")
    print(f"[SERVER] URI : {uri}")
    print("[SERVER] En attente de requêtes...")

    # Boucle serveur
    daemon.requestLoop()

if __name__ == "__main__":
    main()