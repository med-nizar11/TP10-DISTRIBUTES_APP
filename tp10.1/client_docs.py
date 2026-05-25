"""
client_docs.py

Client Pyro5 consommant un service distant de gestion
de documents.
"""

import Pyro5.api


def main():
    """
    Lance le client et effectue plusieurs appels distants.
    """

    # IMPORTANT :
    # Ne jamais utiliser pickle
    Pyro5.config.SERIALIZER = "serpent"


    # Connexion au Name Server
    ns = Pyro5.api.locate_ns()

    # Recherche du service
    uri = ns.lookup("document.service")

    print("[CLIENT] URI trouvée :", uri)

    # Création du proxy distant
    with Pyro5.api.Proxy(uri) as proxy:

        # Liste des documents
        docs = proxy.list_documents()

        print("\n[CLIENT] Documents disponibles :")
        for doc in docs:
            print("-", doc)

        # Lecture d'un document existant
        content = proxy.get_document_content("doc_001")

        print("\n[CLIENT] Contenu de doc_001 :")
        print(content)

        # Test exception document inexistant
        print("\n[CLIENT] Test document inexistant :")

        try:
            proxy.get_document_content("doc_999")
        except Exception as error:
            print("Exception reçue :", error)


if __name__ == "__main__":
    main()
