"""Bug severity prediction"""
import joblib
import numpy as np
from pathlib import Path
from typing import Tuple, Optional
from .preprocessor import preprocess_text


class SeverityPredictor:
    """Bug severity predictor"""
    
    def __init__(self):
        """Initialize predictor"""
        self.model = None
        self.vectorizer = None
        self.loaded = False
        
    def load_model(self):
        """Load trained model and vectorizer"""
        if self.loaded:
            return
        
        base_dir = Path(__file__).resolve().parent.parent
        models_dir = base_dir / "saved_models"
        
        model_path = models_dir / "severity_model.pkl"
        vectorizer_path = models_dir / "severity_vectorizer.pkl"
        
        if not model_path.exists() or not vectorizer_path.exists():
            raise FileNotFoundError(
                "Severity model not found. Please train the model first by running: "
                "python -m ml.severity.train_severity"
            )
        
        self.model = joblib.load(model_path)
        self.vectorizer = joblib.load(vectorizer_path)
        self.loaded = True
        
    def predict(self, description: str) -> Tuple[str, float]:
        """
        Predict bug severity and confidence
        
        Args:
            description: Bug description text
            
        Returns:
            Tuple of (severity, confidence)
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
        Predict with probabilities for all severity levels
        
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
            "severity": prediction,
            "confidence": float(np.max(probabilities)),
            "probabilities": prob_dict
        }


# Global predictor instance
_predictor = SeverityPredictor()


def predict_severity(description: str) -> Tuple[str, float]:
    """
    Predict bug severity
    
    Args:
        description: Bug description text
        
    Returns:
        Tuple of (severity, confidence)
    """
    return _predictor.predict(description)


def predict_severity_detailed(description: str) -> dict:
    """
    Predict severity with detailed probabilities
    
    Args:
        description: Bug description text
        
    Returns:
        Dictionary with prediction and probabilities
    """
    return _predictor.predict_with_probabilities(description)
