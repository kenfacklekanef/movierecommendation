import os
import pandas as pd

def load_movielens100k(path):
    """
    Charge MovieLens 100k (u.data et u.item).
    Args:
        path: dossier contenant u.data et u.item (ex: data/ml-100k)
    Returns:
        ratings (DataFrame), movies (DataFrame)
    """
    udata = os.path.join(path, 'u.data')
    uitem = os.path.join(path, 'u.item')
    if not os.path.exists(udata) or not os.path.exists(uitem):
        raise FileNotFoundError(f"Dataset non trouvé dans {path}. Télécharge MovieLens 100k et place u.data et u.item dans ce dossier.")
    ratings = pd.read_csv(udata, sep='\t', names=['userId','movieId','rating','timestamp'], encoding='latin-1')
    movies = pd.read_csv(uitem, sep='|', names=[
        'movieId','title','release_date','video_release_date','IMDb_URL','unknown','Action','Adventure','Animation',
        'Children','Comedy','Crime','Documentary','Drama','Fantasy','Film-Noir','Horror','Musical','Mystery','Romance',
        'Sci-Fi','Thriller','War','Western'
    ], encoding='latin-1', index_col=False)
    movies = movies[['movieId','title']]
    return ratings, movies
