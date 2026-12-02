"""Text preprocessing for severity prediction"""
import re
from typing import List


def preprocess_text(text: str) -> str:
    """
    Preprocess bug description text for severity prediction
    
    Args:
        text: Raw bug description
        
    Returns:
        Preprocessed text
    """
    if not text:
        return ""
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+', '', text)
    
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    return text


def preprocess_batch(texts: List[str]) -> List[str]:
    """
    Preprocess a batch of texts
    
    Args:
        texts: List of bug descriptions
        
    Returns:
        List of preprocessed texts
    """
    return [preprocess_text(text) for text in texts]
