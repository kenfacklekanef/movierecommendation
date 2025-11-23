import streamlit as st
from src.data_loader import load_movielens100k
from src.recommender import Recommender

st.set_page_config(page_title="MovieRec Lite", layout="centered")
st.title("MovieRec Lite — Recommandations de films")

data_path = "data/ml-100k"  # ajuster si nécessaire
try:
    ratings, movies = load_movielens100k(data_path)
except Exception as e:
    st.error(f"Erreur chargement dataset: {e}")
    st.stop()

rec = Recommender(ratings, movies)

mode = st.radio("Mode", ["Recommandations pour un utilisateur", "Films similaires"])

if mode == "Recommandations pour un utilisateur":
    user_id = st.number_input("Entrez l'ID utilisateur (1-943)", min_value=1, max_value=943, value=1)
    k = st.slider("Nombre de recommandations", 1, 20, 10)
    if st.button("Générer recommandations"):
        try:
            recs = rec.recommend_for_user(user_id, k=k)
            st.write(f"Top {k} recommandations pour l'utilisateur {user_id}:")
            for i, (movieId, title, score) in enumerate(recs, start=1):
                st.write(f"{i}. **{title}** (score={score:.3f})")
        except Exception as e:
            st.error(str(e))

else:
    movie_title = st.text_input("Titre (partiel) ex: Toy Story")
    k = st.slider("Nombre de films similaires", 1, 20, 8)
    if st.button("Trouver similaires"):
        try:
            similar = rec.most_similar_movies(movie_title, k=k)
            st.write(f"Films similaires à **{movie_title}** :")
            for i, (movieId, title, score) in enumerate(similar, start=1):
                st.write(f"{i}. **{title}** (score={score:.3f})")
        except Exception as e:
            st.error(str(e))
