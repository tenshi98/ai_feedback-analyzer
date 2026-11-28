"""Lógica de dominio: Analizador de feedback de clientes asistido por IA local (DeepSeek)."""
from server.services.ollama import OllamaClient


class FeedbackService:
    """Servicio que construye el prompt y delega la generación en Ollama."""

    FALLBACK = "No analysis available."

    def __init__(self, client: OllamaClient) -> None:
        """Guarda el cliente de Ollama inyectado.

        :param client: Cliente configurado para el modelo local.
        :type client: server.services.ollama.OllamaClient
        """
        self._client = client

    def analyze(self, feedback: str) -> str:
        """Construye el prompt de dominio y devuelve el texto generado.

        :returns: Respuesta del modelo o el texto de reserva.
        :rtype: str
        """
        full_prompt = (
            f"Analyze the following customer feedback:\n\n{feedback}\n\n"
            "Provide sentiment analysis (positive, neutral, negative), key themes, "
            "and actionable insights."
        )
        return self._client.generate(full_prompt, self.FALLBACK)
