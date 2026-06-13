"""
Performance Prediction Engine
ML models for predicting employee performance using scikit-learn
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class PerformancePredictor:
    """ML Predictor for employee performance"""
    
    # Feature names and weights
    FEATURES = [
        'attendance_rate',
        'task_completion_rate',
        'delay_rate',
        'feedback_score',
        'kpi_score',
    ]
    
    FEATURE_IMPORTANCE = {
        'attendance_rate': 0.20,
        'task_completion_rate': 0.25,
        'delay_rate': 0.15,
        'feedback_score': 0.15,
        'kpi_score': 0.25,
    }
    
    RISK_THRESHOLDS = {
        'high': 60,
        'medium': 75,
        'low': 85,
    }
    
    def __init__(self, model_type: str = 'random_forest'):
        self.model_type = model_type
        self.model = None
        self.scaler = StandardScaler()
        self.trained = False
        self.model_path = Path(__file__).parent / 'saved_models'
        self.model_path.mkdir(exist_ok=True)
        
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize the ML model"""
        if self.model_type == 'random_forest':
            self.model = RandomForestRegressor(
                n_estimators=100,
                max_depth=10,
                min_samples_split=5,
                random_state=42,
                n_jobs=-1
            )
        elif self.model_type == 'decision_tree':
            self.model = DecisionTreeClassifier(
                max_depth=8,
                random_state=42
            )
        elif self.model_type == 'logistic':
            self.model = LogisticRegression(
                random_state=42,
                max_iter=1000
            )
        else:
            self.model = RandomForestRegressor(n_estimators=50, random_state=42)
    
    def train(self, X: np.ndarray, y: np.ndarray):
        """Train the model"""
        try:
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train/test split
            X_train, X_test, y_train, y_test = train_test_split(
                X_scaled, y, test_size=0.2, random_state=42
            )
            
            # Train model
            self.model.fit(X_train, y_train)
            self.trained = True
            
            # Score
            train_score = self.model.score(X_train, y_train)
            test_score = self.model.score(X_test, y_test)
            
            logger.info(f'Model trained: train_score={train_score:.3f}, test_score={test_score:.3f}')
            
            # Save model
            self.save()
            return test_score
        
        except Exception as e:
            logger.error(f'Training error: {str(e)}')
            return None
    
    def predict(self, features: dict) -> dict:
        """
        Predict performance
        Features: attendance_rate, task_completion_rate, delay_rate, 
                  feedback_score, kpi_score
        """
        try:
            # Extract features in correct order
            X = np.array([[
                features.get('attendance_rate', 70),
                features.get('task_completion_rate', 70),
                features.get('delay_rate', 10),
                features.get('feedback_score', 0.5),
                features.get('kpi_score', 70),
            ]])
            
            # Scale
            X_scaled = self.scaler.transform(X)
            
            # Predict
            predicted_score = self.model.predict(X_scaled)[0]
            predicted_score = float(np.clip(predicted_score, 0, 100))
            
            # Calculate confidence
            if hasattr(self.model, 'predict_proba'):
                confidence = float(np.max(self.model.predict_proba(X_scaled))) * 100
            else:
                confidence = 85.0
            
            # Determine risk level
            if predicted_score >= self.RISK_THRESHOLDS['low']:
                risk_level = 'low'
                label = 'high'
            elif predicted_score >= self.RISK_THRESHOLDS['medium']:
                risk_level = 'medium'
                label = 'medium'
            else:
                risk_level = 'high'
                label = 'low'
            
            # Recommendations
            recommendations = self._generate_recommendations(features, label)
            
            return {
                'predicted_score': round(predicted_score, 2),
                'confidence': round(confidence, 2),
                'risk_level': risk_level,
                'label': label,
                'recommendations': recommendations,
                'features': features,
            }
        
        except Exception as e:
            logger.error(f'Prediction error: {str(e)}')
            return {
                'error': str(e),
                'predicted_score': 70,
                'confidence': 0,
            }
    
    def _generate_recommendations(self, features: dict, label: str) -> list:
        """Generate recommendations based on features"""
        recs = []
        
        if features.get('attendance_rate', 100) < 80:
            recs.append('Improve attendance rate - consider addressing any barriers to regular presence')
        
        if features.get('task_completion_rate', 100) < 70:
            recs.append('Focus on task completion - prioritize pending/active tasks')
        
        if features.get('delay_rate', 0) > 20:
            recs.append('Address task delays - implement time management strategies')
        
        if features.get('feedback_score', 1) < 0:
            recs.append('Improve stakeholder feedback - seek constructive feedback and act on it')
        
        if features.get('kpi_score', 100) < 60:
            recs.append('Boost KPI performance - align goals with company objectives')
        
        if label == 'high':
            recs.append('⭐ Excellent performance - consider for leadership roles or special projects')
        
        return recs if recs else ['Performance is within normal range']
    
    def get_feature_importance(self) -> dict:
        """Get feature importance from model"""
        if hasattr(self.model, 'feature_importances_'):
            importances = self.model.feature_importances_
            return {
                feat: float(imp)
                for feat, imp in zip(self.FEATURES, importances)
            }
        
        return self.FEATURE_IMPORTANCE
    
    def save(self):
        """Save model to disk"""
        try:
            path = self.model_path / f'{self.model_type}_model.pkl'
            joblib.dump(self.model, path)
            logger.info(f'Model saved to {path}')
        except Exception as e:
            logger.error(f'Save error: {str(e)}')
    
    def load(self):
        """Load model from disk"""
        try:
            path = self.model_path / f'{self.model_type}_model.pkl'
            if path.exists():
                self.model = joblib.load(path)
                self.trained = True
                logger.info(f'Model loaded from {path}')
                return True
        except Exception as e:
            logger.error(f'Load error: {str(e)}')
        return False


def create_sample_training_data(n_samples: int = 100) -> tuple:
    """Create sample training data"""
    np.random.seed(42)
    
    # Features
    X = np.random.rand(n_samples, 5) * 100
    X[:, 0] = np.clip(X[:, 0], 50, 100)  # attendance
    X[:, 1] = np.clip(X[:, 1], 30, 100)  # completion
    X[:, 2] = np.clip(X[:, 2], 0, 50)    # delay
    X[:, 3] = np.clip((X[:, 3] - 50) / 50, -1, 1)  # feedback (-1 to 1)
    X[:, 4] = np.clip(X[:, 4], 40, 100)  # kpi
    
    # Target: weighted score
    y = (
        X[:, 0] * 0.20 +
        X[:, 1] * 0.25 +
        (100 - X[:, 2]) * 0.15 +
        (X[:, 3] * 50 + 50) * 0.15 +
        X[:, 4] * 0.25
    )
    
    return X, y
