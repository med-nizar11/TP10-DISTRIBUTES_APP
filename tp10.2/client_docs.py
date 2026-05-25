
"""
client_docs.py

Client sécurisé Pyro5.
"""

import Pyro5.api


def main():
    """
    Lance le client sécurisé.
    """

    # Sérialiseur sécurisé
    Pyro5.config.SERIALIZER = "serpent"

    # Token client
    token = "secret-tp10-2024"

    # Name Server
    ns = Pyro5.api.locate_ns()

    # Recherche du service
    uri = ns.lookup("document.service")

    print("[CLIENT] URI :", uri)

    # Proxy distant
    with Pyro5.api.Proxy(uri) as proxy:

        # Liste des documents
        docs = proxy.list_documents()

        print("\nDocuments disponibles :")

        for doc in docs:
            print("-", doc)

        # Lecture document valide
        content = proxy.get_document_content(
            "doc_001",
            token
        )

        print("\nContenu doc_001 :")
        print(content)

        # Test token invalide
        print("\nTest accès refusé :")

        try:
            proxy.get_document_content(
                "doc_001",
                "mauvais-token"
            )

        except Exception as error:
            print("Exception reçue :", error)


if __name__ == "__main__":
    main()