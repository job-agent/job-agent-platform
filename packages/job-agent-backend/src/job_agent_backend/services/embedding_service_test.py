"""Tests for EmbeddingService."""

from unittest.mock import MagicMock

from job_agent_backend.services.embedding_service import EmbeddingService


class TestEmbeddingService:
    """Tests for embedding generation behavior."""

    def test_embed_query_uses_embedding_model_from_factory(self) -> None:
        """embed_query() resolves embedding model and delegates embedding call."""
        mock_model = MagicMock()
        mock_model.embed_query.return_value = [0.1, 0.2, 0.3]
        mock_model_factory = MagicMock()
        mock_model_factory.get_model.return_value = mock_model

        service = EmbeddingService(model_factory=mock_model_factory)
        result = service.embed_query("python developer")

        assert result == [0.1, 0.2, 0.3]
        mock_model_factory.get_model.assert_called_once_with(model_id="embedding")
        mock_model.embed_query.assert_called_once_with("python developer")

    def test_embed_essay_combines_question_answer_and_keywords(self) -> None:
        """embed_essay() concatenates all essay fields into one payload."""
        mock_model = MagicMock()
        mock_model.embed_query.return_value = [0.4, 0.5, 0.6]
        mock_model_factory = MagicMock()
        mock_model_factory.get_model.return_value = mock_model

        service = EmbeddingService(model_factory=mock_model_factory)
        result = service.embed_essay(
            question="What is Python?",
            answer="Python is a programming language.",
            keywords=["programming", "backend"],
        )

        assert result == [0.4, 0.5, 0.6]
        mock_model.embed_query.assert_called_once_with(
            "What is Python? Python is a programming language. programming backend"
        )

    def test_embed_essay_ignores_missing_fields(self) -> None:
        """embed_essay() builds payload from only non-empty fields."""
        mock_model = MagicMock()
        mock_model.embed_query.return_value = [0.7, 0.8, 0.9]
        mock_model_factory = MagicMock()
        mock_model_factory.get_model.return_value = mock_model

        service = EmbeddingService(model_factory=mock_model_factory)
        result = service.embed_essay(
            question=None,
            answer="Primary content",
            keywords=None,
        )

        assert result == [0.7, 0.8, 0.9]
        mock_model.embed_query.assert_called_once_with("Primary content")
