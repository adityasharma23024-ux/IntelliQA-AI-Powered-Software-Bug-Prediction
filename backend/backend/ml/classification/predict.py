"""Bug classification prediction"""
import joblib
import numpy as np
from pathlib import Path
from typing import Tuple, Optional
from .preprocessor import preprocess_text


class BugClassifier:
    """Bug classification predictor"""
    
    def __init__(self):
        """Initialize classifier"""
        self.model = None
        self.vectorizer = None
        self.loaded = False
        
    def load_model(self):
        """Load trained model and vectorizer"""
        if self.loaded:
            return
        
        base_dir = Path(__file__).resolve().parent.parent
        models_dir = base_dir / "saved_models"
        
        model_path = models_dir / "classification_model.pkl"
        vectorizer_path = models_dir / "classification_vectorizer.pkl"
        
        if not model_path.exists() or not vectorizer_path.exists():
            raise FileNotFoundError(
                "Classification model not found. Please train the model first by running: "
                "python -m ml.classification.train_classifier"
            )
        
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vectorizer_path)
        self.loaded = True
        
    def predict(self, description: str) -> Tuple[str, float]:
        """
        Predict bug category and confidence
        
        Args:
            description: Bug description text
            
        Returns:
            Tuple of (category, confidence)
        """
        if not self.loaded:
            self.load_model()
        
        if not description or not description.strip():
            raise ValueError("Bug description cannot be empty")
        
        # Preprocess
        processed = preprocess_text(description)
        
        if not processed:
            raise ValueError("Bug description contains no valid content after preprocessing")
        
        # Vectorize
        vec = self.vectorizer.transform([processed])
        
        # Predict
        prediction = self.model.predict(vec)[0]
        
        # Get confidence (probability)
        probabilities = self.model.predict_proba(vec)[0]
        confidence = float(np.max(probabilities))
        
        return prediction, confidence
    
    def predict_with_probabilities(self, description: str) -> dict:
        """
        Predict with probabilities for all classes
        
        Args:
            description: Bug description text
            
        Returns:
            Dictionary with prediction and all probabilities
        """
        if not self.loaded:
            self.load_model()
        
        # Preprocess
        processed = preprocess_text(description)
        vec = self.vectorizer.transform([processed])
        
        # Predict
        prediction = self.model.predict(vec)[0]
        probabilities = self.model.predict_proba(vec)[0]
        
        # Create probability dictionary
        classes = self.model.classes_
        prob_dict = {cls: float(prob) for cls, prob in zip(classes, probabilities)}
        
        return {
            "category": prediction,
            "confidence": float(np.max(probabilities)),
            "probabilities": prob_dict
        }


# Global classifier instance
_classifier = BugClassifier()


def classify_bug(description: str) -> Tuple[str, float]:
    """
    Classify a bug description
    
    Args:
        description: Bug description text
        
    Returns:
        Tuple of (category, confidence)
    """
    return _classifier.predict(description)


def classify_bug_detailed(description: str) -> dict:
    """
    Classify bug with detailed probabilities
    
    Args:
        description: Bug description text
        
    Returns:
        Dictionary with prediction and probabilities
    """
    return _classifier.predict_with_probabilities(description)
