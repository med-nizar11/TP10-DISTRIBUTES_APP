"""
TP10.4 - Client sécurisé Pyro5
"""

import Pyro5.api


def main():
    """
    Lance le client sécurisé.
    """

    # Sérialiseur sécurisé
    Pyro5.config.SERIALIZER = "serpent"

    # Token valide
    token = "secret-tp10-2024"

    # Name Server
    ns = Pyro5.api.locate_ns()

    # Recherche service
    uri = ns.lookup(
        "document.service"
    )

    print("[CLIENT] URI :", uri)

    # Proxy
    with Pyro5.api.Proxy(uri) as proxy:

        # =========================
        # TEST NORMAL
        # =========================

        docs = proxy.list_documents()

        print("\nDocuments disponibles :")

        for doc in docs:
            print("-", doc)

        content = proxy.get_document_content(
            "doc_001",
            token
        )

        print("\nContenu doc_001 :")
        print(content)

        # =========================
        # TESTS SÉCURITÉ
        # =========================

        tests = [
            "../../etc",
            12345,
            "",
            "a" * 100,
            None,
            "doc;DROP",
            [],
            {"a": object()}
        ]

        print("\n=== TESTS SÉCURITÉ ===")

        for value in tests:

            try:

                print(f"\nTest avec : {value!r}")

                result = proxy.get_document_content(
                    value,
                    token
                )

                print(result)

            except Exception as error:

                print(
                    "Exception reçue :",
                    error
                )


if __name__ == "__main__":
    main()