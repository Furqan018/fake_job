import streamlit as st
import pandas as pd
import re
import nltk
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

st.set_page_config(
    page_title="Fake Job Detector",
    page_icon="🔍",
    layout="wide"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    .prediction-real {
        background: linear-gradient(135deg, #d4edda, #c3e6cb);
        padding: 25px;
        border-radius: 15px;
        border-left: 6px solid #28a745;
        margin: 20px 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .prediction-fake {
        background: linear-gradient(135deg, #f8d7da, #f5c6cb);
        padding: 25px;
        border-radius: 15px;
        border-left: 6px solid #dc3545;
        margin: 20px 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .keyword-badge {
        background-color: #ff6b6b;
        color: white;
        padding: 5px 12px;
        border-radius: 20px;
        margin: 3px;
        display: inline-block;
        font-size: 0.8em;
    }
</style>
""", unsafe_allow_html=True)

class TextPreprocessor:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
    
    def preprocess_text(self, text):
        if pd.isna(text) or text == "":
            return ""
        text = str(text).lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        text = ' '.join(text.split())
        words = text.split()
        words = [word for word in words if word not in self.stop_words and len(word) > 2]
        words = [self.lemmatizer.lemmatize(word) for word in words]
        return ' '.join(words)

def simple_fake_job_detector(text):
    """Simple rule-based detector for demo purposes"""
    # Common suspicious keywords (from our model analysis)
    suspicious_keywords = [
        'money', 'home', 'earn', 'quick', 'easy', 'immediate', 
        'start', 'hiring', 'make', 'financial', 'freedom', 
        'rich', 'fast', 'cash', 'online', 'work', 'from',
        'no experience', 'weekly', 'monthly', 'salary'
    ]
    
    preprocessor = TextPreprocessor()
    cleaned_text = preprocessor.preprocess_text(text)
    words_in_text = set(cleaned_text.split())
    
    # Count suspicious keywords
    found_keywords = []
    for keyword in suspicious_keywords:
        if keyword in cleaned_text:
            found_keywords.append(keyword)
    
    suspicion_score = len(found_keywords)
    
    # Additional checks
    text_lower = text.lower()
    
    # Check for excessive punctuation
    if text_lower.count('!') > 3:
        suspicion_score += 2
        found_keywords.append('excessive exclamation marks')
    
    # Check for urgency words
    urgency_words = ['urgent', 'immediately', 'asap', 'right away', 'instant']
    for word in urgency_words:
        if word in text_lower:
            suspicion_score += 1
            found_keywords.append('urgency language')
            break
    
    # Check for money amounts with dollar signs
    if '$' in text and any(word in text_lower for word in ['week', 'month', 'earn']):
        suspicion_score += 2
        found_keywords.append('specific money amounts')
    
    # Determine result based on score
    if suspicion_score >= 4:
        confidence = min(95, 60 + (suspicion_score * 5))
        return "🚨 POTENTIALLY FAKE", found_keywords, f"{confidence}%", suspicion_score
    elif suspicion_score >= 2:
        confidence = min(80, 40 + (suspicion_score * 8))
        return "⚠️ SUSPICIOUS", found_keywords, f"{confidence}%", suspicion_score
    else:
        confidence = max(20, 80 - (suspicion_score * 10))
        return "✅ LIKELY REAL", found_keywords, f"{confidence}%", suspicion_score

def main():
    st.markdown('<h1 class="main-header">🔍 Fake Job Posting Detector</h1>', unsafe_allow_html=True)
    
    st.info("🔬 This is a **rule-based detection system**. For full AI-powered analysis, please ensure the model files are in your project folder.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🎯 Analyze Job Posting")
        job_description = st.text_area(
            "Paste the job description here:",
            height=200,
            placeholder="Example of suspicious text:\n'WORK FROM HOME!!! EARN $5000 WEEKLY!!! NO EXPERIENCE NEEDED!!! QUICK HIRING!!!'"
        )
        
        if st.button("🔍 Check if Fake", use_container_width=True) and job_description:
            result, keywords, confidence, score = simple_fake_job_detector(job_description)
            
            st.markdown("---")
            st.subheader("📊 Analysis Results")
            
            if "FAKE" in result:
                st.markdown(f"""
                <div class="prediction-fake">
                    <h2>{result}</h2>
                    <h3>Confidence: {confidence}</h3>
                    <p>Suspicion score: {score}/10</p>
                </div>
                """, unsafe_allow_html=True)
            elif "SUSPICIOUS" in result:
                st.warning(f"**{result}**  \nConfidence: {confidence}  \nSuspicion score: {score}/10")
            else:
                st.markdown(f"""
                <div class="prediction-real">
                    <h2>{result}</h2>
                    <h3>Confidence: {confidence}</h3>
                    <p>Suspicion score: {score}/10</p>
                </div>
                """, unsafe_allow_html=True)
            
            if keywords:
                st.subheader("🚩 Suspicious Elements Found:")
                keywords_html = ""
                for keyword in set(keywords):  # Remove duplicates
                    keywords_html += f"<span class='keyword-badge'>{keyword}</span>"
                st.markdown(keywords_html, unsafe_allow_html=True)
    
    with col2:
        st.subheader("📋 Quick Tips")
        st.markdown("""
        **🚨 Red Flags:**
        - Too many exclamation marks!!!
        - Urgent hiring language
        - Specific high salary amounts
        - "No experience needed"
        - "Work from home" prominently
        - "Easy money" promises
        
        **✅ Good Signs:**
        - Professional language
        - Clear job requirements
        - Company details provided
        - Realistic salary ranges
        - Professional email addresses
        """)

if __name__ == "__main__":
    main()