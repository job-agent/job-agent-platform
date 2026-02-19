"""Service for generating text embeddings."""

from typing import List, Optional

from job_agent_backend.contracts import IEmbeddingService, IModelFactory


class EmbeddingService(IEmbeddingService):
    """Generate embeddings for search queries and essay content."""

    def __init__(self, model_factory: IModelFactory):
        """Initialize service with a model factory."""
        self._model_factory = model_factory

    def embed_query(self, text: str) -> List[float]:
        """Generate an embedding vector for a query string."""
        model = self._model_factory.get_model(model_id="embedding")
        return model.embed_query(text)

    def embed_essay(
        self,
        question: Optional[str],
        answer: Optional[str],
        keywords: Optional[List[str]],
    ) -> List[float]:
        """Generate an embedding vector for essay fields."""
        text = self._build_embedding_text(
            question=question,
            answer=answer,
            keywords=keywords,
        )
        return self.embed_query(text)

    def _build_embedding_text(
        self,
        question: Optional[str],
        answer: Optional[str],
        keywords: Optional[List[str]],
    ) -> str:
        """Build text payload used for essay embeddings."""
        parts = []

        if question:
            parts.append(question)

        if answer:
            parts.append(answer)

        if keywords:
            parts.append(" ".join(keywords))

        return " ".join(parts)
