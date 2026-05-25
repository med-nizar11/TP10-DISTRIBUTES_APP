
"""
TP10.3 - Serveur Pyro5 sécurisé
"""

import re
import logging
import Pyro5.api


# =========================
# CONFIGURATION LOGS
# =========================

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("DocumentService")


@Pyro5.api.expose
class DocumentService:
    """
    Service distant sécurisé.
    """

    _VALID_TOKEN = "secret-tp10-2024"

    def __init__(self):
        """
        Initialise les documents.
        """

        self.documents = {
            "doc_001": "Contenu du document 001",
            "doc_002": "Contenu du document 002",
            "doc_003": "Contenu du document 003"
        }

    # =========================
    # TOKEN
    # =========================

    def _check_token(self, token):
        """
        Vérifie le token d'accès.
        """

        if token != self._VALID_TOKEN:

            logger.warning(
                f"Token invalide reçu : {token!r}"
            )

            raise PermissionError("Accès refusé")

    # =========================
    # VALIDATION DOC_ID
    # =========================

    def _validate_doc_id(self, doc_id):
        """
        Validation stricte du doc_id.
        """

        # Validation type
        if not isinstance(doc_id, str):

            logger.warning(
                f"Type invalide reçu : "
                f"{doc_id!r} ({type(doc_id)})"
            )

            raise TypeError("Paramètre invalide")

        # Validation longueur
        if len(doc_id) < 3 or len(doc_id) > 32:

            logger.warning(
                f"Longueur invalide : {doc_id!r}"
            )

            raise ValueError("Identifiant invalide")

        # Valeurs interdites
        forbidden = ["..", "/", ";"]

        for item in forbidden:

            if item in doc_id:

                logger.warning(
                    f"Pattern interdit détecté : "
                    f"{doc_id!r}"
                )

                raise ValueError("Identifiant invalide")

        # Validation regex
        pattern = r"^[a-zA-Z0-9_]+$"

        if not re.match(pattern, doc_id):

            logger.warning(
                f"Regex invalide : {doc_id!r}"
            )

            raise ValueError("Identifiant invalide")

    # =========================
    # MÉTHODES EXPOSÉES
    # =========================

    def list_documents(self):
        """
        Retourne la liste des documents.
        """

        logger.info("list_documents() appelé")

        return list(self.documents.keys())

    def get_document_content(
        self,
        doc_id,
        token
    ):
        """
        Retourne le contenu sécurisé.
        """

        logger.info(
            f"get_document_content({doc_id})"
        )

        # Vérification sécurité
        self._check_token(token)

        # Validation stricte
        self._validate_doc_id(doc_id)

        # Vérification existence
        if doc_id not in self.documents:

            logger.warning(
                f"Document inexistant : {doc_id!r}"
            )

            raise KeyError(
                "Document introuvable"
            )

        return self.documents[doc_id]

    # =========================
    # MÉTHODES INTERNES
    # =========================

    def _reload_index(self):
        """
        Méthode interne.
        """

        logger.info("Reload index")

    def _get_stats(self):
        """
        Méthode interne.
        """

        return {
            "documents": len(self.documents)
        }


# =========================
# MAIN
# =========================

def main():
    """
    Démarre le serveur.
    """

    # Sérialiseur sécurisé
    Pyro5.config.SERIALIZER = "serpent"

    # Name Server
    ns = Pyro5.api.locate_ns()

    # Daemon
    daemon = Pyro5.api.Daemon()

    # Service
    service = DocumentService()

    # URI
    uri = daemon.register(service)

    # Enregistrement Name Server
    ns.register(
        "document.service",
        uri
    )

    print("[SERVER] TP10.3 démarré")
    print(f"[SERVER] URI : {uri}")

    daemon.requestLoop()


if __name__ == "__main__":
    main()