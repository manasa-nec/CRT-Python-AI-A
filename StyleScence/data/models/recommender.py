import pandas as pd

class FashionRecommender:
    def __init__(self, data_path):
        self.data = pd.read_csv(data_path)

    def recommend(self, gender, season, occasion):
        results = self.data[
            (self.data['gender'] == gender) &
            (self.data['season'].isin([season, 'All'])) &
            (self.data['occasion'] == occasion)
        ]
        return results[['category', 'color']].to_dict(orient='records')