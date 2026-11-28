"""Modelos de respuesta del servicio AI Customer Feedback Analyzer."""
from pydantic import BaseModel, Field


class FeedbackAnalysisResponse(BaseModel):
    """Respuesta del endpoint principal."""

    analysis: str = Field(..., description="Sentimiento, temas e ideas accionables.")
