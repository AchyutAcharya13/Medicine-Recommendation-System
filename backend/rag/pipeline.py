"""
RAG (Retrieval-Augmented Generation) Pipeline for medical knowledge retrieval
"""
import json
import numpy as np
from typing import List, Dict, Tuple, Optional
# Lazy import sentence_transformers
# from sentence_transformers import SentenceTransformer
import faiss


class RAGPipeline:
    """
    Handles vector database operations and retrieval of medical knowledge
    """
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2", index_path: Optional[str] = None):
        """
        Initialize RAG pipeline with embedding model and FAISS index.
        
        Args:
            model_name: Name of the sentence transformer model
            index_path: Path to FAISS index file
        """
        self.model_name = model_name
        self.embedding_model = None  # Lazy load
        self.dimension = None  # Will be set when model is loaded
        self.index = None
        self.metadata = []
        self.index_path = index_path
        
        # Don't load index or create new on init to avoid loading model
        # Will be done lazily when needed
    
    def _load_model(self):
        """Lazy load the embedding model"""
        if self.embedding_model is None:
            from sentence_transformers import SentenceTransformer
            self.embedding_model = SentenceTransformer(self.model_name)
            self.dimension = self.embedding_model.get_sentence_embedding_dimension()
    
    def create_new_index(self):
        """Create a new FAISS index"""
        if self.dimension is None:
            self._load_model()
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata = []
    
    def add_documents(self, documents: List[Dict], metadata_list: List[Dict] = None):
        """
        Add documents to the vector database.
        
        Args:
            documents: List of document texts or list of dicts with 'content' key
            metadata_list: Optional list of metadata for each document
        """
        self._load_model()  # Ensure model is loaded
        
        # Extract text from documents
        texts = []
        for doc in documents:
            if isinstance(doc, dict):
                texts.append(doc.get('content', ''))
            else:
                texts.append(str(doc))
        
        # Generate embeddings
        embeddings = self.embedding_model.encode(texts, convert_to_numpy=True)
        embeddings = embeddings.astype('float32')
        
        # Add to FAISS index
        self.index.add(embeddings)
        
        # Store metadata
        if metadata_list:
            self.metadata.extend(metadata_list)
        else:
            self.metadata.extend([{'text': text, 'index': i} for i, text in enumerate(texts)])
    
    def retrieve(self, query: str, top_k: int = 5) -> List[Dict]:
        """
        Retrieve top-k relevant documents for a query.
        
        Args:
            query: Search query
            top_k: Number of documents to retrieve
            
        Returns:
            List of retrieved documents with scores
        """
        self._load_model()  # Ensure model is loaded
        
        # Generate query embedding
        query_embedding = self.embedding_model.encode([query], convert_to_numpy=True).astype('float32')
        
        # Search in FAISS index
        distances, indices = self.index.search(query_embedding, min(top_k, self.index.ntotal))
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx < len(self.metadata):
                result = {
                    'index': int(idx),
                    'distance': float(distances[0][i]),
                    'similarity_score': 1.0 / (1.0 + distances[0][i]),  # Convert distance to similarity
                    'metadata': self.metadata[idx]
                }
                results.append(result)
        
        return results
    
    def save_index(self, path: str):
        """Save the FAISS index and metadata to disk"""
        if self.index:
            faiss.write_index(self.index, path + '/index.faiss')
            with open(path + '/metadata.json', 'w') as f:
                json.dump(self.metadata, f)
    
    def load_index(self, path: str):
        """Load FAISS index and metadata from disk"""
        self.index = faiss.read_index(path + '/index.faiss')
        with open(path + '/metadata.json', 'r') as f:
            self.metadata = json.load(f)
    
    def get_index_stats(self) -> Dict:
        """Get statistics about the current index"""
        return {
            'total_documents': self.index.ntotal if self.index else 0,
            'embedding_dimension': self.dimension,
            'metadata_count': len(self.metadata)
        }


class MedicalKnowledgeBase:
    """
    Manages medical knowledge base operations
    """
    
    def __init__(self, rag_pipeline: RAGPipeline):
        """
        Initialize knowledge base with RAG pipeline.
        
        Args:
            rag_pipeline: Initialized RAGPipeline instance
        """
        self.rag = rag_pipeline
        self.symptom_disease_map = {}
        self.disease_medicine_map = {}
        self.medicine_interactions = {}
    
    def search_symptoms(self, symptom_query: str, top_k: int = 5) -> List[Dict]:
        """
        Search for diseases related to symptoms.
        
        Args:
            symptom_query: Symptom description
            top_k: Number of results to return
            
        Returns:
            List of relevant diseases and their details
        """
        return self.rag.retrieve(symptom_query, top_k)
    
    def search_medicines(self, disease_query: str, top_k: int = 5) -> List[Dict]:
        """
        Search for medicines related to a disease.
        
        Args:
            disease_query: Disease name or description
            top_k: Number of results to return
            
        Returns:
            List of relevant medicines
        """
        return self.rag.retrieve(disease_query, top_k)
    
    def get_drug_interactions(self, medicine_name: str) -> List[str]:
        """
        Get known drug interactions for a medicine.
        
        Args:
            medicine_name: Name of the medicine
            
        Returns:
            List of interacting medicines
        """
        return self.medicine_interactions.get(medicine_name.lower(), [])
    
    def load_knowledge_base(self, knowledge_file: str):
        """
        Load knowledge base from a JSON file.
        
        Args:
            knowledge_file: Path to knowledge base JSON file
        """
        try:
            with open(knowledge_file, 'r') as f:
                knowledge = json.load(f)
            
            # Load symptom-disease mappings
            self.symptom_disease_map = knowledge.get('symptom_disease_map', {})
            
            # Load disease-medicine mappings
            self.disease_medicine_map = knowledge.get('disease_medicine_map', {})
            
            # Load drug interactions
            self.medicine_interactions = knowledge.get('drug_interactions', {})
            
        except Exception as e:
            print(f"Error loading knowledge base: {e}")
    
    def add_knowledge(self, symptoms_documents: List[Dict], disease_documents: List[Dict]):
        """
        Add medical knowledge documents to the RAG system.
        
        Args:
            symptoms_documents: List of symptom-related documents
            disease_documents: List of disease-related documents
        """
        # Combine and add all documents
        all_documents = symptoms_documents + disease_documents
        self.rag.add_documents(all_documents)
