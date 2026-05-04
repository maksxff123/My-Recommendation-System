# My-Recommendation-System
A Streamlit app using Cosine Similarity and TMDB API integration to deliver real-time, content-based movie recommendations.

# What it does
1. **Search:** You type in a movie name (like "Toy Story").
2. **Compare:** The app looks at the genres of that movie and finds other movies with similar genres using "Cosine Similarity."
3. **Display:** It shows you 5 recommendations with their titles, average ratings, and posters (which it grabs from the internet).

# Tools I used
1. **Streamlit:** For making the web interface.
2. **Pandas:** To handle the movie data (CSV files).
3. **Scikit-Learn:** To calculate how similar movies are to each other.
4. **TMDB API:** To get the movie posters.

# Files in this project
1. `app.py`: The main Python code.
2. `movies.csv`: A list of movie titles and genres.
3. `ratings.csv`: User ratings for the movies (used to calculate the average score).

# How to run it
1. Install the libraries we need by running:
   ```bash
   pip install pandas numpy seaborn matplotlib scikit-learn
