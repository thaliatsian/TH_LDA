import pandas as pd
import numpy as np
import string
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
from gensim.models import Phrases
from gensim.models.phrases import Phraser
from sklearn.impute import KNNImputer
import re

#Download necessary NLTK resources
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download('averaged_perceptron_tagger')
nltk.download('stopwords')
nltk.download('punkt')

#Initialize objects globally 
lemmatizer = WordNetLemmatizer()
stop_words = set(nltk.corpus.stopwords.words('english'))

#KNN imputation and basic cleaning functions
def knn_impute_all_columns(df, n_neighbors=5):
    df_imputed = df.copy()
    df_imputed = df_imputed.replace('', np.nan)
    #Convert potential numeric columns that might have become strings
    for col in df_imputed.columns:
        if df_imputed[col].dtype == 'object':
            try:
                df_imputed[col] = pd.to_numeric(df_imputed[col], errors='ignore')
            except:
                pass
    numeric_cols = df_imputed.select_dtypes(include=['number']).columns.tolist()
    categorical_cols = df_imputed.select_dtypes(exclude=['number']).columns.tolist()
    #Handle numeric columns
    if numeric_cols:
        numeric_cols = [col for col in numeric_cols if not df_imputed[col].isna().all()]
        if numeric_cols:
            imputer = KNNImputer(n_neighbors=n_neighbors)
            imputed_values = imputer.fit_transform(df_imputed[numeric_cols])
            df_imputed[numeric_cols] = pd.DataFrame(imputed_values, columns=numeric_cols, index=df_imputed.index)
    #Handle categorical columns
    for col in categorical_cols:
        if df_imputed[col].isna().any():
            mode_value = df_imputed[col].mode()
            df_imputed[col] = df_imputed[col].fillna(mode_value[0] if not mode_value.empty else "missing")
    return df_imputed

def lowercase_all(df):
    df = df.copy()
    df.columns = df.columns.str.lower()
    text_columns = df.select_dtypes(include=['object']).columns
    for col in text_columns:
        df[col] = df[col].astype(str).str.lower()
    return df

def basic_clean_text(text):
    #Remove punctuation, tokenize, remove stopwords and short words
    if not isinstance(text, str) or pd.isna(text):
        return ""
    text = ''.join(char for char in text if char not in string.punctuation)
    words = nltk.word_tokenize(text)
    filtered_words = [word for word in words if word.lower() not in stop_words and len(word) > 2]
    return " ".join(filtered_words) if filtered_words else ""

def preprocess_data(filepath):
    #Complete preprocessing pipeline: lowercase, clean, drop duplicates, KNN impute
    data = pd.read_csv(filepath)
    data = lowercase_all(data)
    text_columns = data.select_dtypes(include=['object']).columns
    for col in text_columns:
        data[col] = data[col].apply(basic_clean_text).fillna("")
    data = data.drop_duplicates()
    for col in data.select_dtypes(include=['object']).columns:
        data[col] = pd.to_numeric(data[col], errors='ignore')
    data = knn_impute_all_columns(data, n_neighbors=3)
    return data

#Lemmatization and phrase detection functions

def get_wordnet_pos(tag):
    tag_dict = {
        'N': wordnet.NOUN,
        'J': wordnet.ADJ,
        'V': wordnet.VERB,
        'R': wordnet.ADV
    }
    return tag_dict.get(tag, wordnet.NOUN)

def extract_phrases(texts, min_count=5, threshold=10):
    bigram = Phrases(texts, min_count=min_count, threshold=threshold)
    bigram_mod = Phraser(bigram)
    trigram = Phrases(bigram[texts], threshold=threshold)
    trigram_mod = Phraser(trigram)
    texts = [trigram_mod[bigram_mod[doc]] for doc in texts]
    return bigram_mod, trigram_mod, texts

def lemmatize_text(text, bigram_mod=None, trigram_mod=None):
    if not isinstance(text, str) or pd.isna(text):
        return ""
    text = re.sub(r'[^a-zA-Z\s]', '', text.lower())
    words = text.split()
    processed_words = []
    for word in words:
        if word in stop_words or len(word) < 3:
            continue
        tag = nltk.pos_tag([word])[0][1][0].upper()
        pos = get_wordnet_pos(tag)
        lemma = lemmatizer.lemmatize(word, pos=pos)
        processed_words.append(lemma)
    return " ".join(processed_words)

def process_dataframe(df, text_columns=None):
    df_processed = df.copy()
    text_cols = text_columns if text_columns else df.select_dtypes(include=['object']).columns
    #First pass for individual words
    for col in text_cols:
        df_processed[col] = df_processed[col].apply(lemmatize_text)
    #Convert to tokens for phrase detection
    texts = [text.split() for text in df_processed[text_cols[0]]]
    #Detect phrases
    bigram_mod, trigram_mod, texts = extract_phrases(texts)
    #Reconstruct text with phrases
    df_processed[text_cols[0]] = [" ".join(doc) for doc in texts]
    return df_processed, bigram_mod, trigram_mod

if __name__ == "__main__":
    #Preprocess and impute
    preprocessed = preprocess_data('book_dataset.csv')
    #Lemmatize and phrase detection
    df_processed, bigram_model, trigram_model = process_dataframe(preprocessed)
    df_processed.to_csv("final_processed_data.csv", index=False)
    print("Lemmatization and phrase detection complete. Saved to final_processed_data.csv")