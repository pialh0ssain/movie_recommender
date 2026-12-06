import streamlit as st
import pickle
import pandas as pd
from numpy.ma.core import append
import requests


def fetch_poster(movie_id):
    response = requests.get('https://api.themoviedb.org/3/movie/{}?api_key=663ef35ba07dbc039a28a8b39836ab03'.format(movie_id))
    data = response.json()
    return 'https://image.tmdb.org/t/p/w500/' + data['poster_path']

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:7]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
    # fetch posters from API
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_posters

movies = pickle.load(open('movies.pkl', 'rb'))
movie_list = movies['title'].values

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('Find Your Next Movie')

selected_movie_name = st.selectbox(
    'Movie Title',
    movie_list,
    label_visibility="collapsed"
)



if st.button("Get Recommendations", type="primary"):

    try:
        with st.spinner("Finding movies you'll love..."):

            names, posters = recommend(selected_movie_name)

        st.markdown(
            '<div class="section-title">Because You Watched '
            + selected_movie_name
            + ', You Should Definitely Try:</div>',
            unsafe_allow_html=True
        )

        st.markdown("""
        <style>
        .section-title {
            font-size: 24px;
            font-weight: 700;
            margin-top: 30px;
            margin-bottom: 25px;
        }
        </style>
        """, unsafe_allow_html=True)

        cols = st.columns(6)

        for i in range(6):
            with cols[i]:
                st.text(names[i])
                st.image(posters[i])

    except Exception as e:
        st.error(f"Something went wrong: {e}")
