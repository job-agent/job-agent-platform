"""Interface for text embedding service."""

from typing import List, Optional, Protocol


class IEmbeddingService(Protocol):
    """Interface for generating embeddings from text content."""

    def embed_query(self, text: str) -> List[float]:
        """Generate an embedding vector for a single query string."""
        ...

    def embed_essay(
        self,
        question: Optional[str],
        answer: Optional[str],
        keywords: Optional[List[str]],
    ) -> List[float]:
        """Generate an embedding vector for essay fields."""
        ...
