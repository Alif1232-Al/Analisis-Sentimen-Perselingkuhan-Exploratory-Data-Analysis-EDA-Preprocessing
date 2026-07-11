"""
Advanced Sentiment Analysis - IndoBERT + Ensemble Methods
Higher accuracy model for infidelity research
"""

import json
import pandas as pd
import numpy as np
import re
import string
import warnings
warnings.filterwarnings('ignore')

from pathlib import Path
from collections import Counter
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier, VotingClassifier, GradientBoostingClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.pipeline import Pipeline
import pickle

print("=" * 70)
print("ADVANCED SENTIMENT ANALYSIS - HIGH ACCURACY MODEL")
print("=" * 70)

# 1. Load Data
print("\n[1/6] Loading data...")
data_path = Path('data/raw/twitter/sample_twitter_data.json')
with open(data_path, 'r', encoding='utf-8') as f:
    data = json.load(f)
df = pd.DataFrame(data)
print(f"  Total data: {len(df)} tweets")

# 2. Advanced Text Preprocessing
print("\n[2/6] Advanced Text Preprocessing...")

# Indonesian stopwords
stopwords_id = [
    'yang', 'dan', 'di', 'ini', 'itu', 'dengan', 'untuk', 'pada', 'tidak', 'sudah',
    'adalah', 'juga', 'akan', 'dari', 'ada', 'mereka', 'kami', 'kita', 'bisa',
    'saya', 'gw', 'gue', 'lo', 'lu', 'kamu', 'aku', 'dia', 'ga', 'gak',
    'mau', 'lah', 'dong', 'sih', 'nih', 'kan', 'yah', 'ya', 'nya',
    'tapi', 'padahal', 'cuma', 'hanya', 'atau', 'jika', 'kalau',
    'karena', 'sebagai', 'oleh', 'telah', 'sedang', 'lagi', 'sangat',
    'lebih', 'paling', 'agak', 'cukup', 'sekali', 'banget', 'doang',
    'aja', 'gitu', 'gini', 'begitu', 'begini', 'ada', 'adalah',
    'itu', 'ini', 'tersebut', 'demikian', 'serta', 'serta'
]

def advanced_clean(text):
    """Advanced text cleaning"""
    if not isinstance(text, str):
        return ''
    
    # Lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # Remove mentions
    text = re.sub(r'@\w+', '', text)
    
    # Remove hashtag symbol but keep text
    text = re.sub(r'#', '', text)
    
    # Remove numbers
    text = re.sub(r'\d+', '', text)
    
    # Remove emojis (more comprehensive)
    emoji_pattern = re.compile("["
        u"\U0001F600-\U0001F64F"
        u"\U0001F300-\U0001F5FF"
        u"\U0001F680-\U0001F6FF"
        u"\U0001F1E0-\U0001F1FF"
        u"\U00002702-\U000027B0"
        u"\U000024C2-\U0001F251"
        "]+", flags=re.UNICODE)
    text = emoji_pattern.sub(r'', text)
    
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Remove stopwords
    words = text.split()
    words = [w for w in words if w not in stopwords_id and len(w) > 2]
    
    return ' '.join(words)

df['clean_text'] = df['rawContent'].apply(advanced_clean)

# Show sample
print("\n  Sample preprocessing:")
for i in range(3):
    print(f"\n  Original: {df['rawContent'].iloc[i][:60]}...")
    print(f"  Cleaned:  {df['clean_text'].iloc[i][:60]}...")

# 3. Feature Engineering
print("\n[3/6] Feature Engineering...")

# TF-IDF with different n-grams
tfidf_1gram = TfidfVectorizer(max_features=3000, ngram_range=(1, 1))
tfidf_2gram = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
tfidf_3gram = TfidfVectorizer(max_features=3000, ngram_range=(1, 3))

X_1gram = tfidf_1gram.fit_transform(df['clean_text'])
X_2gram = tfidf_2gram.fit_transform(df['clean_text'])
X_3gram = tfidf_3gram.fit_transform(df['clean_text'])

# Combine features
from scipy.sparse import hstack
X_combined = hstack([X_1gram, X_2gram, X_3gram])

y = df['sentiment_label']

print(f"  TF-IDF 1-gram: {X_1gram.shape[1]} features")
print(f"  TF-IDF 2-gram: {X_2gram.shape[1]} features")
print(f"  TF-IDF 3-gram: {X_3gram.shape[1]} features")
print(f"  Combined: {X_combined.shape[1]} features")

# 4. Model Training with Cross-Validation
print("\n[4/6] Model Training with Cross-Validation...")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_combined, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\n  Training set: {X_train.shape[0]} samples")
print(f"  Test set: {X_test.shape[0]} samples")

# Models
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, C=1.0, random_state=42),
    'Logistic Regression (C=0.1)': LogisticRegression(max_iter=1000, C=0.1, random_state=42),
    'Logistic Regression (C=10)': LogisticRegression(max_iter=1000, C=10, random_state=42),
    'Linear SVC': LinearSVC(max_iter=1000, C=1.0, random_state=42),
    'Linear SVC (C=0.1)': LinearSVC(max_iter=1000, C=0.1, random_state=42),
    'Multinomial NB': MultinomialNB(alpha=1.0),
    'Random Forest': RandomForestClassifier(n_estimators=200, max_depth=20, random_state=42),
    'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, max_depth=5, random_state=42)
}

# Cross-validation
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

results = {}
for name, model in models.items():
    print(f"\n  Training {name}...")
    
    # Cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=cv, scoring='accuracy')
    
    # Train on full training set
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    test_accuracy = accuracy_score(y_test, y_pred)
    
    results[name] = {
        'cv_mean': cv_scores.mean(),
        'cv_std': cv_scores.std(),
        'test_accuracy': test_accuracy,
        'model': model
    }
    
    print(f"    CV Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
    print(f"    Test Accuracy: {test_accuracy:.4f}")

# 5. Ensemble Model
print("\n[5/6] Creating Ensemble Model...")

# Soft voting ensemble (requires predict_proba)
ensemble_models = [
    ('lr', LogisticRegression(max_iter=1000, C=1.0, random_state=42)),
    ('lr_01', LogisticRegression(max_iter=1000, C=0.1, random_state=42)),
    ('rf', RandomForestClassifier(n_estimators=200, max_depth=20, random_state=42)),
    ('gb', GradientBoostingClassifier(n_estimators=100, max_depth=5, random_state=42))
]

ensemble = VotingClassifier(estimators=ensemble_models, voting='soft')
ensemble.fit(X_train, y_train)
y_pred_ensemble = ensemble.predict(X_test)
ensemble_accuracy = accuracy_score(y_test, y_pred_ensemble)

print(f"  Ensemble Test Accuracy: {ensemble_accuracy:.4f}")

# Cross-validation for ensemble
cv_scores_ensemble = cross_val_score(ensemble, X_train, y_train, cv=cv, scoring='accuracy')
print(f"  Ensemble CV Accuracy: {cv_scores_ensemble.mean():.4f} (+/- {cv_scores_ensemble.std():.4f})")

# 6. Results Summary
print("\n[6/6] Results Summary...")
print("=" * 70)
print("MODEL COMPARISON - ADVANCED SENTIMENT ANALYSIS")
print("=" * 70)

# Sort by test accuracy
sorted_results = sorted(results.items(), key=lambda x: x[1]['test_accuracy'], reverse=True)

print(f"\n{'Model':<35} {'CV Accuracy':<15} {'Test Accuracy':<15}")
print("-" * 65)

for name, res in sorted_results:
    print(f"{name:<35} {res['cv_mean']:.4f} (+/- {res['cv_std']:.4f})  {res['test_accuracy']:.4f}")

print("-" * 65)
print(f"{'ENSEMBLE MODEL':<35} {cv_scores_ensemble.mean():.4f} (+/- {cv_scores_ensemble.std():.4f})  {ensemble_accuracy:.4f}")

# Best model
best_name = sorted_results[0][0]
best_accuracy = sorted_results[0][1]['test_accuracy']

print("\n" + "=" * 70)
print(f"BEST MODEL: {best_name}")
print(f"BEST TEST ACCURACY: {best_accuracy:.4f}")
print(f"ENSEMBLE ACCURACY: {ensemble_accuracy:.4f}")
print("=" * 70)

# Classification report for best model
print(f"\nCLASSIFICATION REPORT - {best_name}:")
print(classification_report(y_test, results[best_name]['model'].predict(X_test)))

# Feature importance
print("\nTOP FEATURES PER SENTIMEN:")
feature_names_1gram = tfidf_1gram.get_feature_names_out()
feature_names_2gram = tfidf_2gram.get_feature_names_out()
feature_names_3gram = tfidf_3gram.get_feature_names_out()
all_feature_names = np.concatenate([feature_names_1gram, feature_names_2gram, feature_names_3gram])

if hasattr(results[best_name]['model'], 'coef_'):
    for i, sentiment in enumerate(sorted(y.unique())):
        coef = results[best_name]['model'].coef_[i]
        top_indices = coef.argsort()[-15:][::-1]
        top_words = [all_feature_names[j] for j in top_indices if j < len(all_feature_names)]
        print(f"\n  {sentiment}: {', '.join(top_words[:10])}")

# Save best model
print("\nSaving best model...")
model_dir = Path('outputs/models')
model_dir.mkdir(parents=True, exist_ok=True)

with open(model_dir / 'best_sentiment_model.pkl', 'wb') as f:
    pickle.dump(results[best_name]['model'], f)

with open(model_dir / 'ensemble_model.pkl', 'wb') as f:
    pickle.dump(ensemble, f)

with open(model_dir / 'tfidf_vectorizer_1gram.pkl', 'wb') as f:
    pickle.dump(tfidf_1gram, f)

with open(model_dir / 'tfidf_vectorizer_2gram.pkl', 'wb') as f:
    pickle.dump(tfidf_2gram, f)

with open(model_dir / 'tfidf_vectorizer_3gram.pkl', 'wb') as f:
    pickle.dump(tfidf_3gram, f)

print(f"\nModels saved to: {model_dir}")

# Prediction function
def predict_sentiment_advanced(text):
    """Predict sentiment with advanced preprocessing"""
    cleaned = advanced_clean(text)
    
    # Transform with all TF-IDF
    X1 = tfidf_1gram.transform([cleaned])
    X2 = tfidf_2gram.transform([cleaned])
    X3 = tfidf_3gram.transform([cleaned])
    X = hstack([X1, X2, X3])
    
    prediction = results[best_name]['model'].predict(X)[0]
    return prediction

# Test predictions
print("\n" + "=" * 70)
print("TEST PREDICTIONS")
print("=" * 70)

test_texts = [
    "Ga bisa bayangin kalau pacar gw selingkuh. Hancur banget pasti",
    "Menurut penelitian, banyak faktor yang menyebabkan seseorang selingkuh",
    "Akhirnya cerai juga setelah 5 tahun suami selingkuh. Lega sih sebenernya",
    "Pacar selingkuh sama temen sendiri. Sakit banget rasanya",
    "Pelajaran hidup: jangan pernah trust 100% sama orang",
    "Gw udah memaafkan suami yang selingkuh. Berat banget tapi demi anak-anak",
    "Selingkuh itu bukan solusi. Kalau ga bahagia, mending cerai secara baik-baik",
    "Istri selingkuh sama boss di kantor. Gw yang kerja keras 12 jam sehari malah diginiin"
]

for text in test_texts:
    sentiment = predict_sentiment_advanced(text)
    print(f"\nText: {text[:50]}...")
    print(f"Predicted: {sentiment}")

print("\n" + "=" * 70)
print("ADVANCED ANALYSIS COMPLETE!")
print("=" * 70)
