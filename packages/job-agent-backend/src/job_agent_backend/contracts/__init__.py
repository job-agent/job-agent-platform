"""Package-level contracts for job-agent-backend.

This module contains interfaces that are used across multiple services within
job-agent-backend but not by other packages.
"""

from .cv_loader_interface import ICVLoader
from .embedding_service_interface import IEmbeddingService
from .essay_search_service_interface import IEssaySearchService
from .filter_service_interface import IFilterService
from .model_factory_interface import IModelFactory
from .scrapper_client_interface import IScrapperClient

__all__ = [
    "ICVLoader",
    "IEmbeddingService",
    "IEssaySearchService",
    "IFilterService",
    "IModelFactory",
    "IScrapperClient",
]
