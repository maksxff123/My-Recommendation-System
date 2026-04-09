import streamlit as st
import requests
import re 
import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.metrics.pairwise import cosine_similarity

# Application Title
st.title('Movie Recommendation System')

# Data loading with caching so the app doesn't reload the CSV every time we click a button
@st.cache_data 
def load_data():
    # Load the datasets
    movies = pd.read_csv('movies.csv')
    ratings = pd.read_csv('ratings.csv')

    # Calculate average rating for each movie to show in the UI
    avg_rating = ratings.groupby('movieId')['rating'].mean().reset_index()

    # Combine movie info with their average ratings
    movies = movies.merge(avg_rating, on = 'movieId', how = 'left')
    movies['rating'] = movies['rating'].fillna(0) # Fill movies with no ratings with 0

    return movies

movies = load_data()

#Turning text genres into numbers
mlb = MultiLabelBinarizer()
movies['gen_list'] = movies['genres'].str.split('|')
genre_matrix = mlb.fit_transform(movies['gen_list'])

# Using Cosine Similarity to calculate how movies are based on their genres
similarity_matrix = cosine_similarity(genre_matrix)

st.subheader("Find Recommendations")
user_input = st.text_input("Enter a movie title (e.g., Toy Story):")

# Logic to find similar movies
def get_recommendations(title, n=5):

    matches = movies[movies['title'].str.contains(title, case=False, na=False)]
    
    if matches.empty:
        return None, None 
    
    idx = matches.index[0]
    full_title = movies.loc[idx, 'title']
    
    sim_scores = list(enumerate(similarity_matrix[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    
    sim_scores = [s for s in sim_scores if s[0] != idx][:n]
    
    res_indices = [i[0] for i in sim_scores]
    return movies.iloc[res_indices], full_title

# Function to fetch posters from TMDB API
def get_movie_poster(movie_title):
    api_key = "fec2022b69a845c8c0ef006ee5ef51d1"

    # Remove the year from title (e.g., "Toy Story (1995)" -> "Toy Story") for better API searching
    clean_title = re.sub(r'\s\(\d{4}\)', '', movie_title).strip()

    params = {
        'api_key': api_key,
        'query': clean_title   
    }

    try:
        # Request data from TMDB
        response = requests.get("https://api.themoviedb.org/3/search/movie", params=params)
        response.raise_for_status()
        data = response.json()
        if data['results'] and data['results'][0].get('poster_path'):
            poster_path = data['results'][0]['poster_path']
            return f"https://image.tmdb.org/t/p/w500{poster_path}" 
    except Exception as e:
        print(f"Error fetching poster: {e}")

    # Fallback image if no poster is found
    return "https://via.placeholder.com/500x750?text=No+Poster+Found"

# Building the Button and Results UI
if st.button('Show Recommendations'):
    if user_input:
        recommendations, found_title = get_recommendations(user_input)
        
        if recommendations is None:
            st.error(f"Sorry, movie {user_input} was not found.")
        else:
            st.success(f"Since you liked {found_title}, we recommend:")
            
        # Display each recommendation in a nice layout with 2 columns
        for i, row in recommendations.iterrows():
            col1, col2 = st.columns([1, 2])
            with col1: 
                poster_url = get_movie_poster(row['title'])
                st.image(poster_url)
            with col2:
                st.subheader(f"{row['title']}")
                rating_val = row['rating']
                if rating_val > 0:
                    st.write(f' **Rating {rating_val:.1f} /5.0** ')
                else:
                    st.write(f'**Rating: no rating now**')
                st.text(f"Genres: {row['genres']}")
        st.write("---")
    else:
        st.warning("Please enter a movie title.")