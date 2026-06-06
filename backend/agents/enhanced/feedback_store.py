"""
Feedback Learning System
Stores user corrections and applies them to improve future recommendations
"""
from typing import Dict, List, Optional, Any
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.collection import Collection
import json
from backend.models.schemas import UserFeedback, FeedbackPattern


class FeedbackStore:
    """
    Stores and retrieves user feedback for continuous learning.
    Uses MongoDB for persistence and pattern recognition.
    """

    def __init__(self, mongodb_url: str = "mongodb://localhost:27017"):
        self.client = AsyncIOMotorClient(mongodb_url)
        self.db = self.client.medical_recommendation
        self.feedback_collection: Collection = self.db.user_feedback
        self.patterns_collection: Collection = self.db.feedback_patterns

    async def store_feedback(self, feedback: UserFeedback) -> str:
        """
        Store user feedback in the database.

        Args:
            feedback: UserFeedback object containing corrections

        Returns:
            Feedback ID
        """
        feedback_dict = {
            "user_id": feedback.user_id,
            "session_id": feedback.session_id,
            "original_symptoms": feedback.original_symptoms,
            "original_diseases": feedback.original_diseases,
            "original_medicines": feedback.original_medicines,
            "corrected_symptoms": feedback.corrected_symptoms,
            "corrected_diseases": feedback.corrected_diseases,
            "corrected_medicines": feedback.corrected_medicines,
            "feedback_text": feedback.feedback_text,
            "rating": feedback.rating,
            "timestamp": datetime.utcnow(),
            "categories": self._extract_categories(feedback)
        }

        result = await self.feedback_collection.insert_one(feedback_dict)
        feedback_id = str(result.inserted_id)

        # Update patterns
        await self._update_patterns(feedback)

        return feedback_id

    async def get_relevant_feedback(self, symptoms: List[str], diseases: List[str]) -> List[Dict]:
        """
        Retrieve relevant feedback based on symptoms and diseases.

        Args:
            symptoms: List of symptom names
            diseases: List of disease names

        Returns:
            List of relevant feedback entries
        """
        # Create search query based on symptoms and diseases
        symptom_query = {"original_symptoms.name": {"$in": symptoms}} if symptoms else {}
        disease_query = {"original_diseases.name": {"$in": diseases}} if diseases else {}

        query = {}
        if symptom_query or disease_query:
            query = {"$or": [symptom_query, disease_query]}

        cursor = self.feedback_collection.find(query).sort("timestamp", -1).limit(10)
        feedback_list = await cursor.to_list(length=None)

        return feedback_list

    async def get_feedback_patterns(self) -> List[FeedbackPattern]:
        """
        Get learned patterns from feedback history.

        Returns:
            List of feedback patterns
        """
        cursor = self.patterns_collection.find().sort("frequency", -1)
        patterns = await cursor.to_list(length=None)

        return [FeedbackPattern(**pattern) for pattern in patterns]

    async def apply_feedback_corrections(
        self,
        original_symptoms: List[Dict],
        original_diseases: List[Dict],
        original_medicines: List[Dict]
    ) -> Dict[str, Any]:
        """
        Apply learned corrections based on similar past feedback.

        Args:
            original_symptoms: Original symptom analysis
            original_diseases: Original disease analysis
            original_medicines: Original medicine recommendations

        Returns:
            Dictionary with correction suggestions
        """
        corrections = {
            "symptom_corrections": [],
            "disease_corrections": [],
            "medicine_corrections": [],
            "confidence_adjustments": {}
        }

        # Get relevant feedback
        symptoms_names = [s.get("name", "") for s in original_symptoms]
        diseases_names = [d.get("name", "") for d in original_diseases]

        relevant_feedback = await self.get_relevant_feedback(symptoms_names, diseases_names)

        # Analyze patterns and generate corrections
        for feedback in relevant_feedback:
            corrections = self._analyze_feedback_patterns(feedback, corrections)

        return corrections

    def _extract_categories(self, feedback: UserFeedback) -> List[str]:
        """Extract categories from feedback for indexing"""
        categories = []

        if feedback.corrected_symptoms:
            categories.append("symptom_correction")
        if feedback.corrected_diseases:
            categories.append("disease_correction")
        if feedback.corrected_medicines:
            categories.append("medicine_correction")

        if feedback.rating and feedback.rating < 3:
            categories.append("low_rating")
        elif feedback.rating and feedback.rating >= 4:
            categories.append("high_rating")

        return categories

    async def _update_patterns(self, feedback: UserFeedback):
        """Update feedback patterns based on new feedback"""

        # Analyze correction patterns
        patterns_to_update = []

        if feedback.corrected_symptoms:
            for i, (orig, corr) in enumerate(zip(feedback.original_symptoms, feedback.corrected_symptoms)):
                orig_name = orig.get('name', '') if isinstance(orig, dict) else getattr(orig, 'name', '')
                corr_name = corr.get('name', '') if isinstance(corr, dict) else getattr(corr, 'name', '')
                if corr and orig_name != corr_name:
                    patterns_to_update.append({
                        "type": "symptom_correction",
                        "from_symptom": orig_name,
                        "to_symptom": corr_name,
                        "context_diseases": [d.get('name', '') if isinstance(d, dict) else d.name for d in feedback.original_diseases]
                    })

        if feedback.corrected_diseases:
            for i, (orig, corr) in enumerate(zip(feedback.original_diseases, feedback.corrected_diseases)):
                orig_name = orig.get('name', '') if isinstance(orig, dict) else getattr(orig, 'name', '')
                corr_name = corr.get('name', '') if isinstance(corr, dict) else getattr(corr, 'name', '')
                if corr and orig_name != corr_name:
                    patterns_to_update.append({
                        "type": "disease_correction",
                        "from_disease": orig_name,
                        "to_disease": corr_name,
                        "context_symptoms": [s.get('name', '') if isinstance(s, dict) else s.name for s in feedback.original_symptoms]
                    })

        if feedback.corrected_medicines:
            for i, (orig, corr) in enumerate(zip(feedback.original_medicines, feedback.corrected_medicines)):
                orig_name = orig.get('name', '') if isinstance(orig, dict) else getattr(orig, 'name', '')
                corr_name = corr.get('name', '') if isinstance(corr, dict) else getattr(corr, 'name', '')
                if corr and orig_name != corr_name:
                    patterns_to_update.append({
                        "type": "medicine_correction",
                        "from_medicine": orig_name,
                        "to_medicine": corr_name,
                        "context_diseases": [d.get('name', '') if isinstance(d, dict) else d.name for d in feedback.original_diseases]
                    })

        # Update pattern frequencies
        for pattern in patterns_to_update:
            await self._increment_pattern(pattern)

    async def _increment_pattern(self, pattern: Dict):
        """Increment pattern frequency in database"""
        query = {k: v for k, v in pattern.items() if k != "frequency"}

        update_result = await self.patterns_collection.update_one(
            query,
            {"$inc": {"frequency": 1}, "$set": {"last_updated": datetime.utcnow()}},
            upsert=True
        )

    def _analyze_feedback_patterns(self, feedback: Dict, corrections: Dict) -> Dict:
        """Analyze feedback to generate correction suggestions"""

        # Symptom corrections
        if feedback.get("corrected_symptoms"):
            for i, corr in enumerate(feedback["corrected_symptoms"]):
                if corr:
                    orig = feedback["original_symptoms"][i]
                    if orig["name"] != corr["name"]:
                        corrections["symptom_corrections"].append({
                            "from": orig["name"],
                            "to": corr["name"],
                            "confidence": 0.8
                        })

        # Disease corrections
        if feedback.get("corrected_diseases"):
            for i, corr in enumerate(feedback["corrected_diseases"]):
                if corr:
                    orig = feedback["original_diseases"][i]
                    if orig["name"] != corr["name"]:
                        corrections["disease_corrections"].append({
                            "from": orig["name"],
                            "to": corr["name"],
                            "confidence": 0.8
                        })

        # Medicine corrections
        if feedback.get("corrected_medicines"):
            for i, corr in enumerate(feedback["corrected_medicines"]):
                if corr:
                    orig = feedback["original_medicines"][i]
                    if orig["name"] != corr["name"]:
                        corrections["medicine_corrections"].append({
                            "from": orig["name"],
                            "to": corr["name"],
                            "confidence": 0.8
                        })

        return corrections

    async def get_feedback_stats(self) -> Dict[str, Any]:
        """Get statistics about stored feedback"""
        total_feedback = await self.feedback_collection.count_documents({})
        total_patterns = await self.patterns_collection.count_documents({})

        # Get rating distribution
        rating_pipeline = [
            {"$group": {"_id": "$rating", "count": {"$sum": 1}}},
            {"$sort": {"_id": 1}}
        ]
        rating_stats = await self.feedback_collection.aggregate(rating_pipeline).to_list(length=None)

        # Get category distribution
        category_pipeline = [
            {"$unwind": "$categories"},
            {"$group": {"_id": "$categories", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        category_stats = await self.feedback_collection.aggregate(category_pipeline).to_list(length=None)

        return {
            "total_feedback": total_feedback,
            "total_patterns": total_patterns,
            "rating_distribution": {str(r["_id"]): r["count"] for r in rating_stats},
            "category_distribution": {c["_id"]: c["count"] for c in category_stats}
        }