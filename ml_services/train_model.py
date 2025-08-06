#!/usr/bin/env python3
"""
Train the road condition classification model
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from road_condition_model import RoadConditionModel
import structlog

# Setup logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger()

def main():
    """Main training function"""
    logger.info("Starting road condition model training")
    
    # Initialize model
    model = RoadConditionModel()
    
    # Generate synthetic training data
    logger.info("Generating synthetic training data")
    training_data, labels = model.generate_synthetic_data(n_samples=5000)
    
    logger.info("Training data generated", 
                samples=len(training_data), 
                classes=len(set(labels)))
    
    # Train the model
    logger.info("Training model")
    results = model.train(training_data, labels)
    
    # Log results
    logger.info("Training completed", 
                accuracy=results["accuracy"],
                model_path=model.model_path)
    
    # Print detailed results
    print(f"\nTraining Results:")
    print(f"Accuracy: {results['accuracy']:.4f}")
    print(f"Model saved to: {model.model_path}")
    
    # Test the model with some sample data
    logger.info("Testing model with sample data")
    test_data = training_data[:10]  # Use first 10 samples as test
    prediction = model.predict(test_data)
    
    print(f"\nSample Prediction:")
    print(f"Condition: {prediction['condition_type']}")
    print(f"Confidence: {prediction['confidence']:.4f}")
    print(f"Description: {prediction['description']}")
    
    logger.info("Model training and testing completed successfully")

if __name__ == "__main__":
    main() 