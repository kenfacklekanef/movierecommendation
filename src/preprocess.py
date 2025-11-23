import pandas as pd

def build_user_item_matrix(ratings):
    """
    Retourne une matrice user x item avec valeurs de rating (NaN -> 0)
    """
    mat = ratings.pivot_table(index='userId', columns='movieId', values='rating').fillna(0)
    return mat
