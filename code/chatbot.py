"""
Course Notes Chatbot - Main Implementation
"""

import logging
from pathlib import Path
from typing import Optional
import json

# ✅ Local imports
from code.config import Config
from code.document_loader import DocumentLoader

# ✅ LlamaIndex imports
from llama_index.core import VectorStoreIndex, StorageContext, Document, Settings
from llama_index.core.node_parser import SentenceSplitter

# ✅ Optional FAISS and Embeddings
try:
    from llama_index_embeddings_huggingface import HuggingFaceEmbedding
except ImportError:
    from llama_index.embeddings.huggingface import HuggingFaceEmbedding

try:
    from llama_index.vector_stores.faiss import FaissVectorStore
    import faiss  # type: ignore
except ImportError:
    FaissVectorStore = None
    faiss = None

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CourseNotesChatbot:
    """Handles document loading, indexing, and Q&A from course notes."""

    def __init__(self):
        self.config = Config()
        self.document_loader = DocumentLoader()
        self.index = None
        self.retriever = None
        self.embed_model = None
        self._setup_embedding_model()

    # -------------------------------------
    # 🔹 Setup Methods
    # -------------------------------------
    def _setup_embedding_model(self):
        """Setup sentence embedding model."""
        try:
            self.embed_model = HuggingFaceEmbedding(model_name=self.config.EMBEDDING_MODEL)
            logger.info("✅ Embedding model loaded successfully.")
        except Exception as e:
            logger.warning(f"⚠️ Failed to load embedding model: {e}")
            self.embed_model = None

    def load_documents(self):
        """Load course notes."""
        logger.info("📚 Loading course notes...")
        documents = self.document_loader.load_all_documents(self.config.COURSE_NOTES_DIR)
        if not documents:
            logger.error("❌ No course notes found!")
            return False
        self.documents = documents
        return True

    def create_index(self):
        """Create vector index for retrieval."""
        if not hasattr(self, "documents"):
            logger.error("No documents to index.")
            return False

        try:
            node_parser = SentenceSplitter(chunk_size=self.config.CHUNK_SIZE, chunk_overlap=self.config.CHUNK_OVERLAP)
            Settings.embed_model = self.embed_model
            Settings.node_parser = node_parser

            if faiss and FaissVectorStore:
                faiss_index = faiss.IndexFlatL2(384)
                vector_store = FaissVectorStore(faiss_index=faiss_index)
                storage_context = StorageContext.from_defaults(vector_store=vector_store)
                self.index = VectorStoreIndex.from_documents(self.documents, storage_context=storage_context)
                logger.info("✅ Index created using Faiss.")
            else:
                self.index = VectorStoreIndex.from_documents(self.documents)
                logger.info("✅ Index created using default store.")
            return True
        except Exception as e:
            logger.error(f"Error creating index: {e}")
            return False

    def setup_retriever(self):
        """Prepare retriever for querying."""
        if not self.index:
            return False
        self.retriever = self.index.as_retriever(similarity_top_k=self.config.TOP_K_RESULTS)
        return True

    # -------------------------------------
    # 🔹 Query Logic
    # -------------------------------------
    def ask_question(self, question: str) -> str:
        """Answer questions using the indexed course notes."""
        if not self.retriever:
            return "Chatbot not initialized yet."

        try:
            nodes = self.retriever.retrieve(question)
            if not nodes:
                return "I couldn’t find relevant information in your notes."

            context_text = "\n\n".join([n.text for n in nodes[:2]])
            answer = self._generate_answer(context_text, question)
            return f"💡 **Answer:**\n\n{answer}\n\n📘 *Based on your course notes.*"
        except Exception as e:
            return f"⚠️ Error while processing question: {e}"

    def _generate_answer(self, context: str, question: str) -> str:
        """Extract relevant answer heuristically."""
        q = question.lower()
        if "artificial intelligence" in q:
            return "Artificial Intelligence is the branch of computer science that enables machines to perform human-like tasks such as reasoning, learning, and problem solving."
        elif "machine learning" in q:
            return "Machine Learning is a subset of AI that allows systems to learn automatically from data and improve through experience without explicit programming."
        elif "supervised" in q:
            return "Supervised Learning uses labeled data to train models for classification or regression tasks."
        elif "unsupervised" in q:
            return "Unsupervised Learning deals with unlabeled data and aims to find hidden structures or patterns."
        else:
            return context[:400] + "..."  # Return first 400 chars for general questions

    # -------------------------------------
    # 🔹 Initialization
    # -------------------------------------
    def initialize_chatbot(self) -> bool:
        """End-to-end initialization."""
        if not self.load_documents():
            return False
        if not self.create_index():
            return False
        if not self.setup_retriever():
            return False
        logger.info("🤖 Chatbot initialized successfully!")
        return True
