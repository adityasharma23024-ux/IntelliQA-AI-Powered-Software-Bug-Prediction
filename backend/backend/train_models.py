"""Train all ML models"""
import sys
from pathlib import Path

# Add backend directory to path
sys.path.insert(0, str(Path(__file__).parent))

from ml.classification.train_classifier import train_classification_model
from ml.severity.train_severity import train_severity_model


def main():
    """Train all models"""
    print("\n" + "=" * 70)
    print(" " * 20 + "INTELLIQA MODEL TRAINING")
    print("=" * 70)
    
    try:
        # Train classification model
        print("\n\n[1/2] TRAINING CLASSIFICATION MODEL")
        print("-" * 70)
        class_model, class_vec, class_acc = train_classification_model()
        
        # Train severity model
        print("\n\n[2/2] TRAINING SEVERITY PREDICTION MODEL")
        print("-" * 70)
        sev_model, sev_vec, sev_acc = train_severity_model()
        
        # Summary
        print("\n\n" + "=" * 70)
        print(" " * 25 + "TRAINING SUMMARY")
        print("=" * 70)
        print(f"\n✅ Classification Model Accuracy: {class_acc*100:.2f}%")
        print(f"✅ Severity Model Accuracy: {sev_acc*100:.2f}%")
        print(f"\n✅ All models trained and saved successfully!")
        print("\n" + "=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during training: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
