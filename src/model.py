import numpy as np
from sklearn.neighbors import NearestNeighbors

class ItemKNN:
    def __init__(self, n_neighbors=10, metric='cosine'):
        self.n_neighbors = n_neighbors
        self.metric = metric
        self.model = None
        self.item_ids = None
        self.item_matrix = None

    def fit(self, user_item_matrix):
        # user_item_matrix: DataFrame userId x movieId
        self.item_ids = list(user_item_matrix.columns)
        self.item_matrix = user_item_matrix.T.values  # item x user
        self.model = NearestNeighbors(n_neighbors=self.n_neighbors+1, metric=self.metric)
        self.model.fit(self.item_matrix)

    def most_similar(self, item_index, topk=10):
        distances, indices = self.model.kneighbors(self.item_matrix[item_index].reshape(1, -1), n_neighbors=topk+1)
        res = []
        for d, idx in zip(distances[0][1:], indices[0][1:]):
            res.append((int(self.item_ids[idx]), 1.0 - d))
        return res
