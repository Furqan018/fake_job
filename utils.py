import re
import nltk
import pandas as pd
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

class TextPreprocessor:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
    
    def preprocess_text(self, text):
        if pd.isna(text) or text == "":
            return ""
        
        # Convert to lowercase
        text = str(text).lower()
        
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        # Remove stopwords
        words = text.split()
        words = [word for word in words if word not in self.stop_words and len(word) > 2]
        
        # Lemmatization
        words = [self.lemmatizer.lemmatize(word) for word in words]
        
        return ' '.join(words)

def get_prediction_explanation(prediction, probability, important_features, text, preprocessor):
    """
    Generate explanation for the prediction
    """
    cleaned_text = preprocessor.preprocess_text(text)
    words_in_text = set(cleaned_text.split())
    
    # Find matching suspicious keywords
    suspicious_keywords = []
    for feature in important_features['feature']:
        if feature in words_in_text:
            suspicious_keywords.append(feature)
            if len(suspicious_keywords) >= 5:  # Limit to top 5
                break
    
    if prediction == 1:  # Fake
        explanation = {
            "status": "⚠️ POTENTIALLY FAKE JOB POSTING",
            "confidence": f"{probability[1]*100:.1f}%",
            "suspicious_keywords": suspicious_keywords,
            "reasoning": f"This posting contains {len(suspicious_keywords)} suspicious keywords commonly found in fake job postings.",
            "color": "red"
        }
    else:  # Real
        explanation = {
            "status": "✅ LIKELY REAL JOB POSTING",
            "confidence": f"{probability[0]*100:.1f}%",
            "suspicious_keywords": suspicious_keywords[:3],  # Show fewer for real postings
            "reasoning": "This posting appears legitimate based on our analysis.",
            "color": "green"
        }
    
    return explanation