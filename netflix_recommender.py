import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

# Load Netflix data (update path as needed)
df = pd.read_csv("F:/Python learning/Projects/Netflix_Recommender/netflix_titles.csv")

# Preprocess data
df = df.dropna(subset=['title'])
df = df.drop_duplicates(subset=['title'])

# Combine relevant features for content-based filtering
def combine_features(row):
    return str(row['director']) + ' ' + str(row['cast']) + ' ' + str(row['listed_in']) + ' ' + str(row['description'])

df['combined_features'] = df.apply(combine_features, axis=1)

# TF-IDF Vectorization
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(df['combined_features'])

# Streamlit UI
st.title("Netflix Movie Recommender System")
st.write("Select movies you've watched, and get recommendations based on your preferences!")

# User selects previously watched movies
watched_movies = st.multiselect(
    'Select movies you have watched:',
    options=df['title'].values,
    default=[]
)

# Recommendation logic
def get_recommendations(watched_titles, top_n=5):
    if not watched_titles:
        return []
    # Get indices of watched movies
    indices = [df[df['title'] == title].index[0] for title in watched_titles if title in df['title'].values]
    # Compute mean similarity vector
    sim_scores = linear_kernel(tfidf_matrix[indices], tfidf_matrix).mean(axis=0)
    # Get top recommendations (excluding already watched)
    sim_scores = list(enumerate(sim_scores))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    recommended = []
    for idx, score in sim_scores:
        title = df.iloc[idx]['title']
        if title not in watched_titles and title not in recommended:
            recommended.append(title)
        if len(recommended) >= top_n:
            break
    return recommended

if st.button('Get Recommendations'):
    recommendations = get_recommendations(watched_movies, top_n=5)
    if recommendations:
        st.subheader('Recommended for you:')
        for rec in recommendations:
            st.write(f'- {rec}')
    else:
        st.write('Please select at least one movie to get recommendations.')

st.markdown("---")
st.caption("Data source: Netflix Titles Dataset") 