"""
Sentiment Analysis Engine
Using TextBlob and VADER for multi-level sentiment detection
"""
from textblob import TextBlob
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
import logging

logger = logging.getLogger(__name__)

# Download VADER lexicon if not present
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon', quiet=True)


class SentimentAnalyzer:
    """Multi-model sentiment analyzer"""
    
    # Sentiment thresholds
    THRESHOLDS = {
        'positive': 0.1,
        'negative': -0.1,
        'neutral': 0.0,
    }
    
    CONFIDENCE_THRESHOLDS = {
        'high': 0.8,
        'medium': 0.5,
        'low': 0.0,
    }
    
    def __init__(self):
        self.vader = SentimentIntensityAnalyzer()
    
    def analyze(self, text: str) -> dict:
        """
        Analyze sentiment using both TextBlob and VADER
        Returns: {
            'label': 'positive'|'neutral'|'negative',
            'score': float (-1 to 1),
            'confidence': float (0 to 1),
            'textblob_score': float,
            'vader_score': float,
            'details': {...}
        }
        """
        try:
            if not text or len(text.strip()) < 3:
                return self._empty_response()
            
            # TextBlob analysis
            blob = TextBlob(text.strip())
            textblob_polarity = blob.sentiment.polarity  # -1 to 1
            textblob_subjectivity = blob.sentiment.subjectivity  # 0 to 1
            
            # VADER analysis
            vader_scores = self.vader.polarity_scores(text.strip())
            vader_compound = vader_scores['compound']  # -1 to 1
            
            # Ensemble score (weighted average)
            ensemble_score = (textblob_polarity * 0.4 + vader_compound * 0.6)
            
            # Determine label
            if ensemble_score >= self.THRESHOLDS['positive']:
                label = 'positive'
                base_confidence = min(abs(ensemble_score), 1.0)
            elif ensemble_score <= self.THRESHOLDS['negative']:
                label = 'negative'
                base_confidence = min(abs(ensemble_score), 1.0)
            else:
                label = 'neutral'
                base_confidence = 0.5
            
            # Boost confidence based on agreement
            textblob_label = 'positive' if textblob_polarity > 0 else 'negative' if textblob_polarity < 0 else 'neutral'
            vader_label = 'positive' if vader_compound > 0.05 else 'negative' if vader_compound < -0.05 else 'neutral'
            
            agreement_boost = 0.15 if textblob_label == vader_label == label else 0
            confidence = min(base_confidence + agreement_boost, 1.0)
            
            return {
                'label': label,
                'score': round(ensemble_score, 3),
                'confidence': round(confidence, 3),
                'textblob': {
                    'polarity': round(textblob_polarity, 3),
                    'subjectivity': round(textblob_subjectivity, 3),
                },
                'vader': {
                    'compound': round(vader_compound, 3),
                    'positive': round(vader_scores['pos'], 3),
                    'negative': round(vader_scores['neg'], 3),
                    'neutral': round(vader_scores['neu'], 3),
                },
                'text_length': len(text.strip()),
                'text_preview': text.strip()[:100] + ('...' if len(text.strip()) > 100 else ''),
            }
        
        except Exception as e:
            logger.error(f'Sentiment analysis error: {str(e)}')
            return self._error_response(str(e))
    
    def analyze_batch(self, texts: list) -> list:
        """Analyze multiple texts"""
        return [self.analyze(text) for text in texts]
    
    def get_sentiment_distribution(self, texts: list) -> dict:
        """Get distribution of sentiments"""
        results = self.analyze_batch(texts)
        
        distribution = {
            'positive': 0,
            'neutral': 0,
            'negative': 0,
            'total': len(results),
        }
        
        for result in results:
            if 'label' in result:
                distribution[result['label']] += 1
        
        # Calculate percentages
        total = distribution['total']
        if total > 0:
            distribution['positive_pct'] = round((distribution['positive'] / total) * 100, 2)
            distribution['neutral_pct'] = round((distribution['neutral'] / total) * 100, 2)
            distribution['negative_pct'] = round((distribution['negative'] / total) * 100, 2)
        
        return distribution
    
    def get_sentiment_trend(self, texts: list, window_size: int = 5) -> list:
        """Calculate sentiment trend over texts"""
        results = self.analyze_batch(texts)
        trend = []
        
        for i in range(0, len(results), window_size):
            window = results[i:i+window_size]
            avg_score = sum(r.get('score', 0) for r in window) / len(window)
            trend.append({
                'index': i // window_size,
                'avg_score': round(avg_score, 3),
                'sample_size': len(window),
            })
        
        return trend
    
    def _empty_response(self) -> dict:
        """Empty/invalid input response"""
        return {
            'label': 'neutral',
            'score': 0.0,
            'confidence': 0.0,
            'error': 'Text too short or empty',
            'text_length': 0,
        }
    
    def _error_response(self, error: str) -> dict:
        """Error response"""
        return {
            'label': None,
            'score': 0.0,
            'confidence': 0.0,
            'error': error,
        }


# Factory function
def get_sentiment_analyzer() -> SentimentAnalyzer:
    """Get or create sentiment analyzer"""
    return SentimentAnalyzer()


# Example usage
if __name__ == '__main__':
    analyzer = SentimentAnalyzer()
    
    test_texts = [
        "This is amazing! I love this project.",
        "The work is okay, nothing special.",
        "This is terrible and completely disappointing.",
    ]
    
    for text in test_texts:
        result = analyzer.analyze(text)
        print(f"Text: {text}")
        print(f"Sentiment: {result['label']} (score: {result['score']}, confidence: {result['confidence']})")
        print()
