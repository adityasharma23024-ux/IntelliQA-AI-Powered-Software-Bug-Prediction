"""Train bug severity prediction model"""
import pandas as pd
import joblib
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from .preprocessor import preprocess_batch


def train_severity_model():
    """Train bug severity prediction model"""
    
    print("=" * 60)
    print("BUG SEVERITY PREDICTION MODEL TRAINING")
    print("=" * 60)
    
    # Set paths
    base_dir = Path(__file__).resolve().parent.parent
    dataset_path = base_dir / "datasets" / "bug_severity_dataset.csv"
    models_dir = base_dir / "saved_models"
    models_dir.mkdir(exist_ok=True)
    
    print(f"\n📂 Loading dataset from: {dataset_path}")
    
    # Load dataset
    df = pd.read_csv(dataset_path)
    print(f"✅ Loaded {len(df)} samples")
    print(f"\nSeverity distribution:")
    print(df['severity'].value_counts())
    
    # Preprocess descriptions
    print("\n🔄 Preprocessing text data...")
    df['processed_description'] = preprocess_batch(df['description'].tolist())
    
    # Split data
    X = df['processed_description']
    y = df['severity']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n📊 Training samples: {len(X_train)}")
    print(f"📊 Testing samples: {len(X_test)}")
    
    # Create TF-IDF vectorizer
    print("\n🔧 Creating TF-IDF vectorizer...")
    vectorizer = TfidfVectorizer(
        max_features=1000,
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.8
    )
    
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)
    
    print(f"✅ Vocabulary size: {len(vectorizer.vocabulary_)}")
    
    # Train Logistic Regression model
    print("\n🤖 Training Logistic Regression classifier...")
    model = LogisticRegression(
        max_iter=1000,
        random_state=42,
        solver='lbfgs',
        C=1.0
    )
    
    model.fit(X_train_vec, y_train)
    print("✅ Model training completed")
    
    # Evaluate model
    print("\n📈 Evaluating model...")
    y_pred = model.predict(X_test_vec)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"\n🎯 Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
    print("\n📊 Classification Report:")
    print(classification_report(y_test, y_pred))
    
    print("\n📊 Confusion Matrix:")
    cm = confusion_matrix(y_test, y_pred, labels=['Critical', 'High', 'Medium', 'Low'])
    severities = ['Critical', 'High', 'Medium', 'Low']
    print("\nPredicted ->")
    print("Actual ↓\t" + "\t".join(severities))
    for i, sev in enumerate(severities):
        print(f"{sev}\t\t" + "\t".join(str(cm[i][j]) for j in range(len(severities))))
    
    # Save model and vectorizer
    model_path = models_dir / "severity_model.pkl"
    vectorizer_path = models_dir / "severity_vectorizer.pkl"
    
    print(f"\n💾 Saving model to: {model_path}")
    joblib.dump(model, model_path)
    
    print(f"💾 Saving vectorizer to: {vectorizer_path}")
    joblib.dump(vectorizer, vectorizer_path)
    
    print("\n✅ Severity prediction model training completed successfully!")
    print("=" * 60)
    
    return model, vectorizer, accuracy


if __name__ == "__main__":
    train_severity_model()
