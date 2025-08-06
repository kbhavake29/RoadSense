import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import joblib
import json
from typing import List, Dict, Any, Tuple
import structlog

logger = structlog.get_logger()

class RoadConditionModel:
    def __init__(self, model_path: str = "models/road_condition_model.pkl"):
        self.model_path = model_path
        self.model = None
        self.scaler = StandardScaler()
        self.classes = ['smooth', 'rough', 'pothole', 'speed_bump', 'construction']
        
    def prepare_features(self, sensor_data: List[Dict[str, Any]]) -> np.ndarray:
        """Prepare features from sensor data"""
        features = []
        
        for data in sensor_data:
            # Extract accelerometer features
            acc_x = data.get('accelerometer_x', 0.0)
            acc_y = data.get('accelerometer_y', 0.0)
            acc_z = data.get('accelerometer_z', 0.0)
            acc_magnitude = np.sqrt(acc_x**2 + acc_y**2 + acc_z**2)
            
            # Extract gyroscope features
            gyro_x = data.get('gyroscope_x', 0.0)
            gyro_y = data.get('gyroscope_y', 0.0)
            gyro_z = data.get('gyroscope_z', 0.0)
            gyro_magnitude = np.sqrt(gyro_x**2 + gyro_y**2 + gyro_z**2)
            
            # Calculate statistical features
            acc_mean = np.mean([acc_x, acc_y, acc_z])
            acc_std = np.std([acc_x, acc_y, acc_z])
            gyro_mean = np.mean([gyro_x, gyro_y, gyro_z])
            gyro_std = np.std([gyro_x, gyro_y, gyro_z])
            
            # Speed feature
            speed = data.get('speed', 0.0)
            
            feature_vector = [
                acc_x, acc_y, acc_z, acc_magnitude,
                gyro_x, gyro_y, gyro_z, gyro_magnitude,
                acc_mean, acc_std, gyro_mean, gyro_std,
                speed
            ]
            features.append(feature_vector)
        
        return np.array(features)
    
    def train(self, training_data: List[Dict[str, Any]], labels: List[str]) -> Dict[str, float]:
        """Train the road condition classification model"""
        logger.info("Starting model training", data_points=len(training_data))
        
        # Prepare features
        X = self.prepare_features(training_data)
        y = np.array(labels)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        
        # Save model
        self.save_model()
        
        logger.info("Model training completed", accuracy=accuracy)
        
        return {
            "accuracy": accuracy,
            "classification_report": classification_report(y_test, y_pred, output_dict=True)
        }
    
    def predict(self, sensor_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Predict road condition from sensor data"""
        if self.model is None:
            self.load_model()
        
        if not sensor_data:
            return {
                "condition_type": "unknown",
                "confidence": 0.0,
                "description": "No sensor data provided"
            }
        
        # Prepare features
        X = self.prepare_features(sensor_data)
        
        if len(X) == 0:
            return {
                "condition_type": "unknown",
                "confidence": 0.0,
                "description": "Invalid sensor data"
            }
        
        # Scale features
        X_scaled = self.scaler.transform(X)
        
        # Make prediction
        predictions = self.model.predict(X_scaled)
        probabilities = self.model.predict_proba(X_scaled)
        
        # Get most common prediction
        from collections import Counter
        pred_counter = Counter(predictions)
        most_common_pred = pred_counter.most_common(1)[0][0]
        
        # Calculate confidence based on probability
        avg_probability = np.mean(probabilities, axis=0)
        confidence = max(avg_probability)
        
        # Get description
        description = self._get_condition_description(most_common_pred)
        
        return {
            "condition_type": most_common_pred,
            "confidence": float(confidence),
            "description": description,
            "metadata": {
                "predictions": predictions.tolist(),
                "probabilities": probabilities.tolist(),
                "data_points": len(sensor_data)
            }
        }
    
    def _get_condition_description(self, condition_type: str) -> str:
        """Get description for road condition type"""
        descriptions = {
            "smooth": "Road surface is in good condition",
            "rough": "Road surface shows signs of wear",
            "pothole": "Pothole detected - severe road damage",
            "speed_bump": "Speed bump or traffic calming device",
            "construction": "Construction zone detected",
            "unknown": "Unable to determine road condition"
        }
        return descriptions.get(condition_type, "Unknown road condition")
    
    def save_model(self) -> None:
        """Save the trained model"""
        import os
        os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
        
        model_data = {
            "model": self.model,
            "scaler": self.scaler,
            "classes": self.classes
        }
        joblib.dump(model_data, self.model_path)
        logger.info("Model saved", path=self.model_path)
    
    def load_model(self) -> None:
        """Load the trained model"""
        try:
            model_data = joblib.load(self.model_path)
            self.model = model_data["model"]
            self.scaler = model_data["scaler"]
            self.classes = model_data["classes"]
            logger.info("Model loaded", path=self.model_path)
        except Exception as e:
            logger.error("Failed to load model", error=str(e))
            # Initialize with default model
            self.model = RandomForestClassifier(n_estimators=10, random_state=42)
            self.scaler = StandardScaler()
    
    def generate_synthetic_data(self, n_samples: int = 1000) -> Tuple[List[Dict[str, Any]], List[str]]:
        """Generate synthetic training data"""
        np.random.seed(42)
        
        data = []
        labels = []
        
        # Smooth road data
        for _ in range(n_samples // 5):
            data.append({
                'accelerometer_x': np.random.normal(0, 0.1),
                'accelerometer_y': np.random.normal(0, 0.1),
                'accelerometer_z': np.random.normal(9.8, 0.1),
                'gyroscope_x': np.random.normal(0, 0.01),
                'gyroscope_y': np.random.normal(0, 0.01),
                'gyroscope_z': np.random.normal(0, 0.01),
                'speed': np.random.uniform(20, 60)
            })
            labels.append('smooth')
        
        # Rough road data
        for _ in range(n_samples // 5):
            data.append({
                'accelerometer_x': np.random.normal(0, 0.5),
                'accelerometer_y': np.random.normal(0, 0.5),
                'accelerometer_z': np.random.normal(9.8, 0.3),
                'gyroscope_x': np.random.normal(0, 0.05),
                'gyroscope_y': np.random.normal(0, 0.05),
                'gyroscope_z': np.random.normal(0, 0.05),
                'speed': np.random.uniform(15, 50)
            })
            labels.append('rough')
        
        # Pothole data
        for _ in range(n_samples // 5):
            data.append({
                'accelerometer_x': np.random.normal(0, 2.0),
                'accelerometer_y': np.random.normal(0, 2.0),
                'accelerometer_z': np.random.normal(9.8, 1.0),
                'gyroscope_x': np.random.normal(0, 0.2),
                'gyroscope_y': np.random.normal(0, 0.2),
                'gyroscope_z': np.random.normal(0, 0.2),
                'speed': np.random.uniform(10, 40)
            })
            labels.append('pothole')
        
        # Speed bump data
        for _ in range(n_samples // 5):
            data.append({
                'accelerometer_x': np.random.normal(0, 1.5),
                'accelerometer_y': np.random.normal(0, 1.5),
                'accelerometer_z': np.random.normal(9.8, 0.8),
                'gyroscope_x': np.random.normal(0, 0.15),
                'gyroscope_y': np.random.normal(0, 0.15),
                'gyroscope_z': np.random.normal(0, 0.15),
                'speed': np.random.uniform(5, 30)
            })
            labels.append('speed_bump')
        
        # Construction data
        for _ in range(n_samples // 5):
            data.append({
                'accelerometer_x': np.random.normal(0, 1.0),
                'accelerometer_y': np.random.normal(0, 1.0),
                'accelerometer_z': np.random.normal(9.8, 0.5),
                'gyroscope_x': np.random.normal(0, 0.1),
                'gyroscope_y': np.random.normal(0, 0.1),
                'gyroscope_z': np.random.normal(0, 0.1),
                'speed': np.random.uniform(5, 25)
            })
            labels.append('construction')
        
        return data, labels 